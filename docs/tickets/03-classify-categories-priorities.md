# Ticket 3: Classify categories and priorities with Python rules

Status: To do
Estimate: 3 hours
Dependencies: Ticket 2.
PRD links: Processing Rules 7–8, Acceptance Criteria 12, 13.

## Purpose

Teach Python to classify each complaint from its text using simple keyword rules. Python picks a category and a priority, and flags urgent complaints. The rules must be easy to read and easy to explain to a beginner.

This ticket also adds `python_priority`: a rule-based High, Moderate or Low from the complaint text. The PRD only requires the urgent flag, so this is a small extension. It lets Python and ChatGPT urgency be compared later. Your own priority in the CSV stays your label.

## Files

| Action | File | Job |
|---|---|---|
| Edit | `src/config.py` | Add keyword lists and priority word lists |
| Create | `src/classifier.py` | Category, priority and urgent rules |
| Edit | `src/main.py` | Call the classifier and show the new columns |
| Create | `docs/classification_rules.md` | The rules in plain English |

## Steps

1. Create the files:
   ```
   New-Item src\classifier.py, docs\classification_rules.md -ItemType File
   ```
2. In `config.py`, add one keyword dictionary: category name to a list of words or phrases. Starter lists, to tune later:
   - Payment Issue: charged, charge, payment, refund, billing, invoice, card, deducted, overcharged, transaction
   - Delivery Delay: delivery, delivered, late, delay, shipping, parcel, courier, tracking, arrived, package
   - Product Defect: broken, defective, damaged, faulty, cracked, not working, stopped working, wrong item, quality, scratched
   - Customer Service: support, agent, rude, unhelpful, ignored, no reply, representative, hung up, staff
   - Account Problem: login, log in, password, locked, username, reset, sign in, verification, account
3. In `config.py`, add the priority word lists. Write words without apostrophes, because cleaned text has no punctuation:
   - High words: urgent, immediately, fraud, charged twice, still waiting, never arrived, locked out, stolen, unsafe, cancel, lawyer, legal
   - Moderate words: late, delayed, delay, wrong, damaged, broken, faulty, not working, no reply, ignored, cannot, unable, waiting, refund, overcharged, reset
   - Add a short list of urgent words for the urgent flag (urgent, immediately, charged twice, fraud, still waiting).
4. In `classifier.py`, write these functions:
   - `classify_category(clean_text)`: for each category, count how many of its keywords appear in the text. Highest count wins. A tie, or zero matches everywhere, gives `Needs Review`.
   - `classify_priority(clean_text)`: High if any High word appears, otherwise Moderate if any Moderate word appears, otherwise Low.
   - `is_urgent(record)`: true if the assigned priority is High or the text contains an urgent word.
   - `classify_record(record)`: adds `python_category`, `python_priority` and `urgent` to the record.
5. In `main.py`, classify every record after cleaning, and show `python_category` and `python_priority` next to the assigned values in the table.
6. Write `docs/classification_rules.md`: the keyword lists, the tie rule, the priority rule and the urgent rule, each in one or two plain sentences.
7. Run the tests below. You may tune keywords and priority words in this ticket and Ticket 4 only. Don't tune them to force a match with your own labels. Wrong answers are useful findings.
8. Commit:
   ```
   git add .
   git commit -m "Add keyword category and priority classification"
   git push
   ```

## Acceptance criteria

- [ ] Every record gets `python_category` (one of the five categories or `Needs Review`), `python_priority` (High, Moderate or Low) and `urgent` (true or false).
- [ ] A tie or no keyword match gives `Needs Review`.
- [ ] The original complaint text is never changed by classification.
- [ ] The keyword and priority lists sit in `config.py`, and `docs/classification_rules.md` matches them.
- [ ] Results are the same on every run.
- [ ] The code uses conditions, loops, functions, and comparison, logical (`and`, `or`, `not`) and membership (`in`) operators.

## Tests

| Check | How | Expected |
|---|---|---|
| Normal run | `python src\main.py` | 24 rows with Python category and priority, no errors |
| Spot-check | Read 5 rows: complaint, Python category, Python priority | Each is sensible, or you can explain why it isn't |
| Tie and no-match | See below | Rows C901 and C902 are `Needs Review`; C903 is Payment Issue and High |
| Same every time | `python src\main.py > run1.txt` then `python src\main.py > run2.txt` then `Compare-Object (Get-Content run1.txt) (Get-Content run2.txt)` then `Remove-Item run1.txt, run2.txt` | Nothing printed |
| Rules documented | Compare `classification_rules.md` with `config.py` | Same words |

Tie and no-match test:
```
@"
customer_id,customer_name,query_category,complaint_priority,complaint_text
C901,Test One,Payment Issue,Low,I want a refund for my delivery please
C902,Test Two,Payment Issue,Low,Hello I have a question about something else entirely
C903,Test Three,Payment Issue,High,URGENT I was charged twice and need this fixed immediately
"@ | Set-Content tests\fixtures\temp_classify_test.csv
python src\main.py tests\fixtures\temp_classify_test.csv
Remove-Item tests\fixtures\temp_classify_test.csv
```
If your keyword lists contain other words that appear in these sentences, change the test sentences, not the expected idea (one tie, one no-match, one clear High payment complaint).
