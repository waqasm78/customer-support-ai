# main.py - entry point. Run: python src\main.py [complaints_csv_path]
import sys
from pathlib import Path

from ai_json import count_expectations, find_risky_replies, load_json, validate_ai_json
from classifier import classify_record
from config import DEFAULT_AI_JSON_FILE, DEFAULT_DATA_FILE, PROJECT_ROOT
from loader import (
    add_fields,
    group_by_category,
    load_and_validate,
    sort_records,
)
from stats import build_summary, save_results

# the script writes its output files here
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"


def display_classified(records):
    """Print assigned and Python results side by side."""
    print(
        f"{'ID':<6}{'Assigned category':<19}{'Python category':<19}"
        f"{'Assigned':<10}{'Python':<10}{'Urgent':<8}Complaint"
    )
    print("-" * 105)
    for r in records:
        text = r["complaint_text"]
        if len(text) > 30:
            text = text[:30] + "..."
        print(
            f"{r['customer_id']:<6}{r['query_category']:<19}"
            f"{r['python_category']:<19}{r['complaint_priority']:<10}"
            f"{r['python_priority']:<10}{str(r['urgent']):<8}{text}"
        )


def show_ai_json_check(path, records):
    """Load the AI JSON file, then print problems, warnings and counts."""
    print("\nAI JSON CHECK")
    data = load_json(path)
    if data is None:  # load_json already printed the reason
        return

    valid_ids = {record["customer_id"] for record in records}
    problems = validate_ai_json(data, valid_ids)
    if problems:
        print(f"Problems found: {len(problems)}")
        for problem in problems:
            print(f"  Problem: {problem}")
    else:
        print("No problems found.")

    # only run the other checks when the file has the right shape
    if isinstance(data, dict) and isinstance(data.get("complaints"), list):
        for warning in find_risky_replies(data):
            print(f"  Warning: {warning}")
        print("Expectation counts:")
        for name, number in count_expectations(data).items():
            print(f"  {name}: {number}")


def main():
    # a path typed after the script name replaces the default file
    if len(sys.argv) > 1:
        path = sys.argv[1]
    else:
        path = DEFAULT_DATA_FILE

    valid, skipped = load_and_validate(path)
    print(f"Loaded {len(valid)} valid records. Skipped {len(skipped)}.")

    for item in skipped:
        row_id = item["row"].get("customer_id") or "(no ID)"
        print(f"  Skipped {row_id}: {item['reason']}")

    # missing file: the loader already printed a message, so stop here
    if not Path(path).exists():
        return

    records = [add_fields(record) for record in valid]
    records = [classify_record(record) for record in records]
    records = sort_records(records)
    groups = group_by_category(records)

    print()
    display_classified(records)
    print()
    for category, items in groups.items():
        print(f"{category}: {len(items)}")

    # summary: print it and save it (an empty file gives zero counts)
    summary_text = build_summary(records, skipped)
    print()
    print(summary_text)
    save_results(records, summary_text, PROCESSED_DIR)
    print(f"\nSaved results to {PROCESSED_DIR}")

    # Ticket 6: check the AI JSON. The 3rd path is the JSON file.
    # (The 2nd path is the ChatGPT results CSV, used from Ticket 7.)
    if len(sys.argv) > 3:
        json_path = sys.argv[3]
    else:
        json_path = DEFAULT_AI_JSON_FILE
    show_ai_json_check(json_path, records)


if __name__ == "__main__":
    main()
