# Ticket 7: Compare Python and AI classifications and select critical issues

Status: To do
Estimate: 4 hours
Dependencies: Ticket 4 (Python results), Ticket 5 (`chatgpt_results.csv`), Ticket 6 (`ai_analysis.json`).
PRD links: Processing Rules 12–15, Comparison and Critical Issues, Acceptance Criteria 26–31.

## Purpose

Python loads ChatGPT's CSV, matches it to the complaints by Customer ID and builds the comparison. You then explain every difference and pick exactly three critical issues, using evidence from both Python and ChatGPT.

## Files

| Action | File | Job |
|---|---|---|
| Create | `src/comparison.py` | Load and check AI CSV, match, compare, agreement |
| Edit | `src/main.py` | Run the comparison step |
| Create (by the script) | `data/processed/comparison.csv` | One row per complaint |
| Create | `tests/fixtures/bad_ai_results_test.csv` | AI CSV with deliberate errors |
| Create | `reports/comparison_notes.md` | Reason for every mismatch |
| Create | `reports/critical_issues.md` | Scoring table and the three chosen issues |

## Steps

1. Create the files:
   ```
   New-Item src\comparison.py, reports\comparison_notes.md, reports\critical_issues.md -ItemType File
   ```
2. In `comparison.py`, write:
   - `load_ai_results(path)`: reads the CSV like the complaints file, with `FileNotFoundError` handling.
   - `validate_ai_row(row, valid_ids, seen_ids)`: trims spaces, compares category and urgency ignoring capitals, and rejects unknown IDs, duplicate IDs, invalid categories and invalid urgency, each with a reason.
   - `match_results(records, ai_rows)`: a dictionary keyed by Customer ID. A complaint with no AI row is reported as `Missing AI result`.
   - `build_comparison_rows(...)`: one row per complaint with `customer_id`, `assigned_category`, `python_category`, `ai_category`, `python_matches_assigned`, `ai_matches_assigned`, `python_matches_ai`, `assigned_priority`, `python_priority`, `ai_urgency`, `ai_urgency_matches_assigned`, `python_priority_matches_ai_urgency` (yes or no for the match columns).
   - `agreement(rows, column)`: returns a percentage as a `float`.
   - `save_comparison(rows, folder)`: writes `data/processed/comparison.csv`.
3. In `main.py`, after the Python summary, run the comparison, print the number of mismatches and the agreement percentage for each pair (category: Python vs assigned, AI vs assigned, Python vs AI; urgency: AI vs assigned).
4. Make the test file and break the copy:
   ```
   copy ai\outputs\chatgpt_results.csv tests\fixtures\bad_ai_results_test.csv
   ```
   In the copy: delete the row for `C024`, change one category to `Billing`, change one urgency to `Critical`, add a duplicate of one existing row, and add a row with ID `C999`.
5. In `comparison_notes.md`, write the agreement percentages, then one row per mismatch: Customer ID, assigned, Python, ChatGPT, and a one-line reason. Pick each reason from this list: more than one issue in the complaint, missing keyword, slang or sarcasm, ChatGPT used context, ChatGPT made a mistake, arguable original label. End with 3–4 plain sentences on the overall pattern.
6. In `critical_issues.md`:
   1. Make a table of 5–8 candidate issues taken from Python's counts (`python_summary.txt`), ChatGPT's recurring concerns and the expectation counts (`ai_analysis.json`). Columns: issue, number of High-priority complaints, number of repeats, customer damage (1–3: money lost, order blocked, trust lost), evidence (Customer IDs).
   2. Rank them: High-priority count first, then repeats, then damage. Take the top three. Write each as a short heading with its evidence IDs and one sentence on why it matters.
   3. Open every cited complaint and confirm it supports the claim. Use only Verified or Corrected items from the validation log.
7. Run the tests, then commit:
   ```
   git add .
   git commit -m "Add Python vs ChatGPT comparison and critical issues"
   git push
   ```

## Acceptance criteria

- [ ] Python loads `ai/outputs/chatgpt_results.csv` and matches rows to complaints by Customer ID.
- [ ] `data/processed/comparison.csv` has 24 rows and all the columns above.
- [ ] Python prints the mismatch count and agreement percentages, and they match a hand count.
- [ ] The bad test file reports the unknown ID, duplicate ID, invalid category, invalid urgency and the missing complaint, with no crash.
- [ ] Every mismatch has a written reason in `comparison_notes.md`.
- [ ] `critical_issues.md` shows the scoring table and exactly three critical issues, each with at least two real Customer IDs.
- [ ] The three issues follow the ranking rule and use both Python counts and ChatGPT concerns.

## Tests

| Check | Command | Expected |
|---|---|---|
| Normal run | `python src\main.py data\raw\complaints.csv ai\outputs\chatgpt_results.csv` | Percentages printed, no errors |
| Row count | `(Import-Csv data\processed\comparison.csv).Count` | `24` |
| Bad AI results | `python src\main.py data\raw\complaints.csv tests\fixtures\bad_ai_results_test.csv` | Five problems reported, no traceback |
| Missing AI file | `python src\main.py data\raw\complaints.csv ai\none.csv` | Friendly message, no traceback |
| Hand-count one pair | `(Import-Csv data\processed\comparison.csv \| Where-Object { $_.python_matches_ai -eq 'yes' }).Count` divided by 24, times 100 | Equals the printed Python vs ChatGPT percentage |
| Reasons complete | `(Import-Csv data\processed\comparison.csv \| Where-Object { $_.python_matches_ai -eq 'no' -or $_.ai_matches_assigned -eq 'no' -or $_.python_matches_assigned -eq 'no' }).Count` | Equals the number of rows in `comparison_notes.md` |
| Cited IDs are real | Check every ID in `critical_issues.md` against `complaints.csv` | None unknown |
| Earlier work | `python src\main.py` | Tickets 2–4 output unchanged |
