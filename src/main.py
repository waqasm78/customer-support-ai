# main.py - entry point. Run: python src\main.py [complaints_csv_path]
import sys

from config import DEFAULT_DATA_FILE
from loader import (
    add_fields,
    display_records,
    group_by_category,
    load_and_validate,
    sort_records,
)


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

    if not valid:
        return

    records = [add_fields(record) for record in valid]
    records = sort_records(records)
    groups = group_by_category(records)

    print()
    display_records(records)
    print()
    for category, items in groups.items():
        print(f"{category}: {len(items)}")


if __name__ == "__main__":
    main()
