# stats.py - counts, summary text and saving the Python output files.
import csv

from config import ALLOWED_CATEGORIES, ALLOWED_PRIORITIES

RESULT_COLUMNS = [
    "customer_id",
    "customer_name",
    "query_category",
    "complaint_priority",
    "python_category",
    "python_priority",
    "urgent",
    "word_count",
]


def count_by(records, field):
    """Return a dictionary: value of the field -> how many records have it."""
    counts = {}
    for record in records:
        value = record[field]
        counts[value] = counts.get(value, 0) + 1
    return counts


def count_pairs(records, field1, field2):
    """Count combinations, for example (category, priority) -> number."""
    counts = {}
    for record in records:
        pair = (record[field1], record[field2])
        counts[pair] = counts.get(pair, 0) + 1
    return counts


def most_common(counts):
    """Return a list of the name(s) with the highest count.
    More than one name means a tie. An empty dictionary gives []."""
    if not counts:
        return []
    top = max(counts.values())
    return [name for name, number in counts.items() if number == top]


def average(values):
    """Return the average as a float. An empty list gives 0.0."""
    if len(values) == 0:  # avoid dividing by zero
        return 0.0
    return float(sum(values)) / len(values)


def percentage(part, total):
    """Return part as a percentage of total (float, 1 decimal)."""
    if total == 0:
        return 0.0
    return round(part * 100.0 / total, 1)


def counts_lines(counts, order):
    """Make one text line per name, in a fixed order, 0 if not counted."""
    lines = []
    for name in order:
        lines.append(f"  {name}: {counts.get(name, 0)}")
    return lines


def names_text(names):
    """Join tied names, or say 'none' when there are no records."""
    if not names:
        return "none"
    return ", ".join(names)


def build_summary(records, skipped):
    """Return the summary as one text block."""
    total = len(records)
    category_order = ALLOWED_CATEGORIES + ["Needs Review"]

    assigned_cats = count_by(records, "query_category")
    python_cats = count_by(records, "python_category")
    assigned_pris = count_by(records, "complaint_priority")
    python_pris = count_by(records, "python_priority")
    pairs = count_pairs(records, "query_category", "complaint_priority")

    urgent_count = 0
    for record in records:
        if record["urgent"]:
            urgent_count += 1

    avg_words = round(average([r["word_count"] for r in records]), 1)
    review_pct = percentage(python_cats.get("Needs Review", 0), total)

    lines = ["PYTHON SUMMARY", "=" * 40]
    lines.append(f"Total records loaded: {total}")
    lines.append(f"Total records skipped: {len(skipped)}")
    lines.append("")
    lines.append("Complaints per assigned category:")
    lines += counts_lines(assigned_cats, ALLOWED_CATEGORIES)
    lines.append("Complaints per Python category:")
    lines += counts_lines(python_cats, category_order)
    lines.append("Complaints per assigned priority:")
    lines += counts_lines(assigned_pris, ALLOWED_PRIORITIES)
    lines.append("Complaints per Python priority:")
    lines += counts_lines(python_pris, ALLOWED_PRIORITIES)
    lines.append("Assigned category and priority together:")
    for category in ALLOWED_CATEGORIES:
        parts = []
        for priority in ALLOWED_PRIORITIES:
            parts.append(f"{priority} {pairs.get((category, priority), 0)}")
        lines.append(f"  {category}: " + ", ".join(parts))
    lines.append("")
    lines.append(f"Most common assigned category: {names_text(most_common(assigned_cats))}")
    lines.append(f"Most common Python category: {names_text(most_common(python_cats))}")
    lines.append(f"Urgent complaints: {urgent_count}")
    lines.append(f"Average words per complaint: {avg_words}")
    lines.append(f"Needs Review: {review_pct}%")
    return "\n".join(lines)


def save_results(records, summary_text, folder):
    """Write python_results.csv and python_summary.txt into the folder.
    The folder is created if it is missing."""
    folder.mkdir(parents=True, exist_ok=True)

    with open(folder / "python_results.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=RESULT_COLUMNS, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(records)

    with open(folder / "python_summary.txt", "w", encoding="utf-8") as file:
        file.write(summary_text + "\n")
