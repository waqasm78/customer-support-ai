# comparison.py - load and check the ChatGPT results CSV, match it to the
# complaints by Customer ID and compare it with Python and the assigned labels.
import csv

from config import ALLOWED_CATEGORIES, ALLOWED_PRIORITIES

# The four columns the ChatGPT results file must have.
AI_FIELDS = ["customer_id", "ai_category", "ai_urgency", "ai_reason"]

# Shown when a complaint has no valid ChatGPT row.
MISSING = "Missing AI result"

COMPARISON_COLUMNS = [
    "customer_id",
    "assigned_category",
    "python_category",
    "ai_category",
    "python_matches_assigned",
    "ai_matches_assigned",
    "python_matches_ai",
    "assigned_priority",
    "python_priority",
    "ai_urgency",
    "ai_urgency_matches_assigned",
    "python_priority_matches_ai_urgency",
]


def load_ai_results(path):
    """Read the ChatGPT CSV into a list of dictionaries.
    Returns None if the file is missing, so main can stop."""
    try:
        with open(path, newline="", encoding="utf-8-sig") as file:
            return list(csv.DictReader(file))
    except FileNotFoundError:
        print(f"Could not find AI results file: {path}")
        return None


def find_allowed(value, allowed):
    """Return the allowed spelling that matches value (capitals ignored).
    Returns None if there is no match."""
    for item in allowed:
        if item.lower() == value.lower():
            return item
    return None


def validate_ai_row(row, valid_ids, seen_ids):
    """Check one ChatGPT row. Returns (True, "") or (False, reason)."""
    try:
        # A missing column raises KeyError. "or ''" covers short rows.
        values = {}
        for field in AI_FIELDS:
            values[field] = (row[field] or "").strip()
    except KeyError as error:
        return False, f"missing column: {error.args[0]}"

    customer_id = values["customer_id"]
    if customer_id not in valid_ids:
        return False, f"unknown ID: {customer_id or '(empty)'}"
    if customer_id in seen_ids:
        return False, f"duplicate ID: {customer_id}"
    if find_allowed(values["ai_category"], ALLOWED_CATEGORIES) is None:
        return False, f"invalid category: {values['ai_category']}"
    if find_allowed(values["ai_urgency"], ALLOWED_PRIORITIES) is None:
        return False, f"invalid urgency: {values['ai_urgency']}"
    return True, ""


def load_and_check_ai(path, valid_ids):
    """Load the file and split rows into good rows and skipped rows.
    Returns (None, []) if the file is missing."""
    rows = load_ai_results(path)
    if rows is None:
        return None, []

    good = []
    skipped = []
    seen_ids = set()

    for row in rows:
        is_valid, reason = validate_ai_row(row, valid_ids, seen_ids)
        if is_valid:
            # keep ChatGPT's answer, with the standard spelling for matching
            clean = {
                "customer_id": row["customer_id"].strip(),
                "ai_category": find_allowed(row["ai_category"].strip(), ALLOWED_CATEGORIES),
                "ai_urgency": find_allowed(row["ai_urgency"].strip(), ALLOWED_PRIORITIES),
                "ai_reason": (row["ai_reason"] or "").strip(),
            }
            good.append(clean)
            seen_ids.add(clean["customer_id"])
        else:
            skipped.append({"row": row, "reason": reason})

    return good, skipped


def match_results(records, ai_rows):
    """Return (ai_by_id, missing_ids).
    ai_by_id is a dictionary keyed by Customer ID.
    missing_ids lists the complaints that have no ChatGPT row."""
    ai_by_id = {}
    for row in ai_rows:
        ai_by_id[row["customer_id"]] = row

    missing_ids = []
    for record in records:
        if record["customer_id"] not in ai_by_id:
            missing_ids.append(record["customer_id"])
    return ai_by_id, sorted(missing_ids)


def yes_no(first, second):
    """'yes' if the two values are the same, otherwise 'no'."""
    if first == second:
        return "yes"
    return "no"


def build_comparison_rows(records, ai_by_id):
    """One row per complaint, in Customer ID order."""
    rows = []
    for record in sorted(records, key=lambda r: r["customer_id"]):
        ai = ai_by_id.get(record["customer_id"])
        if ai is None:
            ai_category = MISSING
            ai_urgency = MISSING
            ai_matches_assigned = "n/a"
            python_matches_ai = "n/a"
            urgency_matches = "n/a"
            python_urgency_matches = "n/a"
        else:
            ai_category = ai["ai_category"]
            ai_urgency = ai["ai_urgency"]
            ai_matches_assigned = yes_no(ai_category, record["query_category"])
            python_matches_ai = yes_no(record["python_category"], ai_category)
            urgency_matches = yes_no(ai_urgency, record["complaint_priority"])
            python_urgency_matches = yes_no(record["python_priority"], ai_urgency)

        rows.append({
            "customer_id": record["customer_id"],
            "assigned_category": record["query_category"],
            "python_category": record["python_category"],
            "ai_category": ai_category,
            "python_matches_assigned": yes_no(record["python_category"], record["query_category"]),
            "ai_matches_assigned": ai_matches_assigned,
            "python_matches_ai": python_matches_ai,
            "assigned_priority": record["complaint_priority"],
            "python_priority": record["python_priority"],
            "ai_urgency": ai_urgency,
            "ai_urgency_matches_assigned": urgency_matches,
            "python_priority_matches_ai_urgency": python_urgency_matches,
        })
    return rows


def count_category_mismatches(rows):
    """Number of complaints where at least one category pair disagrees."""
    count = 0
    for row in rows:
        if (
            row["python_matches_assigned"] == "no"
            or row["ai_matches_assigned"] == "no"
            or row["python_matches_ai"] == "no"
        ):
            count += 1
    return count


def agreement(rows, column):
    """Percentage of 'yes' in a match column (float, 1 decimal).
    Rows marked 'n/a' (no ChatGPT row) are left out."""
    yes = 0
    compared = 0
    for row in rows:
        if row[column] == "yes":
            yes += 1
            compared += 1
        elif row[column] == "no":
            compared += 1
    if compared == 0:  # avoid dividing by zero
        return 0.0
    return round(yes * 100.0 / compared, 1)


def save_comparison(rows, folder):
    """Write comparison.csv into the folder (created if missing)."""
    folder.mkdir(parents=True, exist_ok=True)
    with open(folder / "comparison.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=COMPARISON_COLUMNS)
        writer.writeheader()
        writer.writerows(rows)
