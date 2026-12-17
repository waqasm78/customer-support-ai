# classifier.py - rule-based category, priority and urgent flag.
from config import (
    CATEGORY_KEYWORDS,
    HIGH_WORDS,
    MODERATE_WORDS,
    URGENT_WORDS,
)


def count_matches(text, words):
    """Count how many words or phrases from the list appear in the text."""
    count = 0
    for word in words:
        if word in text:  # membership test on the cleaned text
            count += 1
    return count


def classify_category(clean_text):
    """Return the category with the most keyword matches.
    A tie, or no matches at all, gives 'Needs Review'."""
    scores = {}
    for category, words in CATEGORY_KEYWORDS.items():
        scores[category] = count_matches(clean_text, words)

    best_score = max(scores.values())
    winners = [c for c, score in scores.items() if score == best_score]

    if best_score == 0 or len(winners) > 1:
        return "Needs Review"
    return winners[0]


def classify_priority(clean_text):
    """High if a High word appears, else Moderate if a Moderate word
    appears, else Low."""
    if count_matches(clean_text, HIGH_WORDS) > 0:
        return "High"
    elif count_matches(clean_text, MODERATE_WORDS) > 0:
        return "Moderate"
    else:
        return "Low"


def is_urgent(record):
    """True if the assigned priority is High or an urgent word appears."""
    has_urgent_word = count_matches(record["clean_text"], URGENT_WORDS) > 0
    return record["complaint_priority"] == "High" or has_urgent_word


def classify_record(record):
    """Add python_category, python_priority and urgent to the record.
    The original complaint text is not touched."""
    record["python_category"] = classify_category(record["clean_text"])
    record["python_priority"] = classify_priority(record["clean_text"])
    record["urgent"] = is_urgent(record)
    return record
