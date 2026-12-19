# ai_json.py - load the AI JSON file and check its structure and content.
import json

from config import ALLOWED_EXPECTATIONS, RISKY_PHRASES

# The four top-level keys the JSON file must have.
REQUIRED_KEYS = [
    "complaints",
    "recurring_concerns",
    "improvement_areas",
    "recommendations",
]


def load_json(path):
    """Read the JSON file. Prints a friendly message and returns None on error."""
    try:
        with open(path, encoding="utf-8-sig") as file:
            return json.load(file)
    except FileNotFoundError:
        print(f"Could not find JSON file: {path}")
    except json.JSONDecodeError as error:
        print(f"Not valid JSON: {path}")
        print(f"  Problem near line {error.lineno}, column {error.colno}: {error.msg}")
    return None


def check_complaints(complaints, valid_ids):
    """Check the 'complaints' list. Returns a list of problem texts."""
    problems = []
    seen_ids = set()

    for item in complaints:
        customer_id = item.get("customer_id", "(no ID)")

        if customer_id not in valid_ids:
            problems.append(f"unknown ID: {customer_id}")
        elif customer_id in seen_ids:
            problems.append(f"ID appears more than once: {customer_id}")
        seen_ids.add(customer_id)

        expectation = item.get("expectation", "")
        if expectation not in ALLOWED_EXPECTATIONS:
            problems.append(f"{customer_id}: expectation not allowed: '{expectation}'")

        reply = (item.get("suggested_response") or "").strip()
        if reply == "":
            problems.append(f"{customer_id}: suggested_response is empty")
        elif not 40 <= len(reply) <= 400:
            problems.append(
                f"{customer_id}: suggested_response is {len(reply)} characters (needs 40-400)"
            )

    # any real complaint that has no object in the file
    for customer_id in sorted(valid_ids):
        if customer_id not in seen_ids:
            problems.append(f"missing complaint: {customer_id}")

    return problems


def check_concerns(concerns, valid_ids):
    """Each recurring concern needs text and at least two real, different IDs."""
    problems = []
    for item in concerns:
        text = (item.get("concern") or "").strip()
        if text == "":
            problems.append("a recurring concern has no text")
        ids = item.get("customer_ids", [])
        real_ids = {i for i in ids if i in valid_ids}
        if len(real_ids) < 2:
            problems.append(
                f"concern '{text or '(no text)'}' has only {len(real_ids)} real ID(s), needs 2"
            )
    return problems


def validate_ai_json(data, valid_ids):
    """Return a list of problems. An empty list means the file passed."""
    if not isinstance(data, dict):
        return ["the top level of the file must be an object { ... }"]

    problems = []
    for key in REQUIRED_KEYS:
        try:
            data[key]  # a missing key raises KeyError
        except KeyError:
            problems.append(f"missing key: {key}")
    if problems:
        return problems  # the checks below need all four keys

    problems += check_complaints(data["complaints"], valid_ids)
    problems += check_concerns(data["recurring_concerns"], valid_ids)

    if len(data["improvement_areas"]) == 0:
        problems.append("improvement_areas is empty")
    if len(data["recommendations"]) == 0:
        problems.append("recommendations is empty")

    return problems


def find_risky_replies(data):
    """Return warnings for replies that contain a risky phrase.
    These are for you to review. They are not errors."""
    warnings = []
    for item in data.get("complaints", []):
        reply = (item.get("suggested_response") or "").lower()
        for phrase in RISKY_PHRASES:
            if phrase in reply:
                warnings.append(f"{item.get('customer_id', '(no ID)')}: reply contains '{phrase}'")
    return warnings


def count_expectations(data):
    """Return a dictionary: expectation -> number of complaints."""
    counts = {}
    for item in data.get("complaints", []):
        value = item.get("expectation", "(missing)")
        counts[value] = counts.get(value, 0) + 1
    return counts
