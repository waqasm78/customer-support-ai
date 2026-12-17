# loader.py - load, validate, clean, sort, group and display complaints.
import csv
import re

from config import (
    ALLOWED_CATEGORIES,
    ALLOWED_PRIORITIES,
    PRIORITY_SCORES,
    REQUIRED_FIELDS,
)


def load_csv(path):
    """Read the CSV into a list of dictionaries (one per row)."""
    try:
        # utf-8-sig also copes with files that start with a hidden BOM mark
        with open(path, newline="", encoding="utf-8-sig") as file:
            return list(csv.DictReader(file))
    except FileNotFoundError:
        print(f"Could not find file: {path}")
        return []


def validate_record(row, seen_ids):
    """Check one row. Returns (True, "") or (False, reason)."""
    try:
        # Read all five fields. A missing column raises KeyError.
        # "or ''" covers short rows, where the value is None.
        values = {}
        for field in REQUIRED_FIELDS:
            values[field] = (row[field] or "").strip()
    except KeyError as error:
        return False, f"missing column: {error.args[0]}"

    for field in REQUIRED_FIELDS:
        if values[field] == "":
            return False, f"empty field: {field}"

    customer_id = values["customer_id"]
    # ID must be the letter C followed by 3 digits
    try:
        digits = customer_id[1:]
        if customer_id[0] != "C" or len(digits) != 3 or not digits.isdigit():
            raise ValueError("bad ID format")
        int(digits)  # converting the digits to a number
    except ValueError:
        return False, f"invalid ID format: {customer_id}"

    if not 2 <= len(values["customer_name"]) <= 50:
        return False, "customer_name must be 2-50 characters"
    if values["query_category"] not in ALLOWED_CATEGORIES:
        return False, f"invalid category: {values['query_category']}"
    if values["complaint_priority"] not in ALLOWED_PRIORITIES:
        return False, f"invalid priority: {values['complaint_priority']}"
    if not 20 <= len(values["complaint_text"]) <= 400:
        return False, "complaint_text must be 20-400 characters"
    if customer_id in seen_ids:
        return False, f"duplicate ID: {customer_id}"

    return True, ""


def load_and_validate(path):
    """Load the file and split rows into valid records and skipped rows."""
    rows = load_csv(path)
    valid = []
    skipped = []
    seen_ids = set()

    for row in rows:
        is_valid, reason = validate_record(row, seen_ids)
        if is_valid:
            # keep the stripped values
            record = {}
            for field in REQUIRED_FIELDS:
                record[field] = row[field].strip()
            valid.append(record)
            seen_ids.add(record["customer_id"])
        else:
            skipped.append({"row": row, "reason": reason})

    return valid, skipped


def clean_text(text):
    """Return a lowercase copy with no punctuation and single spaces."""
    text = text.lower()
    text = re.sub(r"[^\w\s]", "", text)  # remove punctuation
    return " ".join(text.split())  # split() drops extra spaces, join adds one


def add_fields(record):
    """Add clean_text, priority_score and word_count to the record."""
    record["clean_text"] = clean_text(record["complaint_text"])  # str
    # priority text -> number (int conversion)
    record["priority_score"] = int(PRIORITY_SCORES[record["complaint_priority"]])
    # number of words in the original text, as an int
    record["word_count"] = int(len(record["complaint_text"].split()))
    return record


def sort_key(record):
    # minus sign puts the highest score first; ID breaks ties
    return (-record["priority_score"], record["customer_id"])


def sort_records(records):
    """Highest priority first, then by Customer ID."""
    return sorted(records, key=sort_key)


def group_by_category(records):
    """Return a dictionary: category name -> list of records."""
    groups = {}
    for record in records:
        category = record["query_category"]
        if category not in groups:
            groups[category] = []
        groups[category].append(record)
    return groups


def display_records(records):
    """Print one line per record in aligned columns."""
    print(f"{'ID':<6}{'Name':<20}{'Category':<18}{'Priority':<10}Complaint")
    print("-" * 100)
    for r in records:
        text = r["complaint_text"]
        if len(text) > 50:
            text = text[:50] + "..."
        print(
            f"{r['customer_id']:<6}{r['customer_name']:<20}"
            f"{r['query_category']:<18}{r['complaint_priority']:<10}{text}"
        )
