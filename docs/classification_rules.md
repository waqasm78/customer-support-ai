# Classification Rules

These are the rules Python uses to label each complaint. The word lists live in `src\config.py`. Python reads the cleaned copy of the complaint (lowercase, no punctuation, single spaces). The original text is never changed.

## Category rule

For each category, Python counts how many of its words or phrases appear in the cleaned complaint. The category with the highest count wins. If two or more categories tie for the highest count, or if no word matches at all, the result is `Needs Review`.

| Category | Words and phrases |
|---|---|
| Payment Issue | charged, charge, payment, refund, billing, invoice, card, deducted, overcharged, transaction |
| Delivery Delay | delivery, delivered, late, delay, shipping, parcel, courier, tracking, arrived, package |
| Product Defect | broken, defective, damaged, faulty, cracked, not working, stopped working, wrong item, quality, scratched |
| Customer Service | support, agent, rude, unhelpful, ignored, no reply, representative, hung up, staff |
| Account Problem | login, log in, password, locked, username, reset, sign in, verification, account |

A word counts once, however many times it appears. Matching looks for the word anywhere in the text, so "charge" is also found inside "charger".

## Priority rule

Python gives each complaint a `python_priority`:

1. **High** if any High word appears.
2. Otherwise **Moderate** if any Moderate word appears.
3. Otherwise **Low**.

| Priority | Words and phrases |
|---|---|
| High | urgent, immediately, fraud, charged twice, still waiting, never arrived, locked out, stolen, unsafe, cancel, lawyer, legal |
| Moderate | late, delayed, delay, wrong, damaged, broken, faulty, not working, no reply, ignored, cannot, unable, waiting, refund, overcharged, reset |

This is separate from the `complaint_priority` in the CSV, which is my own label.

## Urgent rule

A complaint is marked urgent (`urgent` = True) if its assigned `complaint_priority` is High, or if its cleaned text contains one of: urgent, immediately, charged twice, fraud, still waiting.

## Known limits (findings, not bugs)

- A complaint with no listed word gets `Needs Review`.
- Python does not understand meaning. It only counts words.
- A word inside a longer word can match by accident.
- The word lists are frozen after Ticket 4, so the comparison with ChatGPT stays fair.
