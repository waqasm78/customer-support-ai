# Ticket 2: Load, validate and clean complaint records

Status: To do
Estimate: 3–4 hours
Dependencies: Ticket 1 (dataset and bad-record file).
PRD links: Processing Rules 1–6 and 11, Acceptance Criteria 7–11, 14, 15, 18.

## Purpose

Write the first part of the Python program. It reads the CSV safely, rejects bad rows with a clear reason, cleans the text, adds useful fields, sorts and groups the records, and displays them. It must never crash on bad data.

## Files

| Action | File | Job |
|---|---|---|
| Create | `src/config.py` | Constants shared by all modules |
| Create | `src/loader.py` | Load, validate, clean, organise, display |
| Create | `src/main.py` | Entry point (first version) |

## Steps

1. Create the files:
   ```
   New-Item src\config.py, src\loader.py, src\main.py -ItemType File
   ```
2. **`config.py`** holds named constants (capital letters):
   - the allowed categories list and allowed priorities list, copied exactly from the PRD,
   - a dictionary of priority scores: High = 3, Moderate = 2, Low = 1,
   - the default data file path, built from the script's own location with `pathlib` so it works from any folder.
3. **`loader.py`** has these functions, each with one job:
   - `load_csv(path)`: opens the file with UTF-8 encoding and reads rows into a list of dictionaries with `csv.DictReader`. Catches `FileNotFoundError`, prints a friendly message (such as "Could not find file: ..."), and returns an empty list.
   - `validate_record(row, seen_ids)`: strips spaces, then checks: all five fields present and not empty; ID is `C` plus 3 digits; name length 2–50; category and priority are in the allowed lists; text length 20–400; ID not already in `seen_ids`. Returns valid or not, plus a reason. Catches `KeyError` for a missing column and `ValueError` where the ID digits are converted to a number.
   - `load_and_validate(path)`: loops over the rows with `for`, returns valid records and a list of skipped rows with reasons.
   - `clean_text(text)`: returns a new string that is lowercase, trimmed, has single spaces and no punctuation. The original text is never changed.
   - `add_fields(record)`: adds `clean_text` (string), `priority_score` (int, looked up from the dictionary) and `word_count` (int). Comment each type conversion.
   - `sort_records(records)`: highest `priority_score` first, then by Customer ID.
   - `group_by_category(records)`: a dictionary of category name to list of records (assigned category).
   - `display_records(records)`: one line per record with ID, name, category, priority and the first ~50 characters of the complaint (add `...` if cut). Use f-strings with fixed widths so columns line up.
4. **`main.py`**: if a file path is typed after the script name (`sys.argv`), use it, otherwise use the default. Call `load_and_validate`, print `Loaded X valid records. Skipped Y.`, print each skipped row with its reason, then add fields, sort, group and display.
5. Run the tests below, then commit:
   ```
   git add .
   git commit -m "Add CSV loading, validation, cleaning, sorting and display"
   git push
   ```

## Acceptance criteria

- [ ] Running on `complaints.csv` prints `Loaded 24 valid records. Skipped 0.`
- [ ] Running on `bad_records_test.csv` skips each bad row and prints the reason, with no traceback.
- [ ] A missing file gives a clear message and no traceback.
- [ ] A file with a missing column gives a clear message and no traceback.
- [ ] Records are stored as a list of dictionaries and displayed sorted High priority first.
- [ ] Messy complaints have a tidy `clean_text`, and the original text is unchanged.
- [ ] `priority_score` and `word_count` are integers.
- [ ] The code uses `if`/`elif`/`else`, `for` loops, functions, and `try/except` for `FileNotFoundError`, `KeyError` and `ValueError`.
- [ ] Every file is short and readable (aim for under about 200 lines).

## Tests

| Check | Command | Expected |
|---|---|---|
| Normal run | `python src\main.py` | `Loaded 24 valid records. Skipped 0.` and a table of 24 rows, High first |
| Bad records | `python src\main.py tests\fixtures\bad_records_test.csv` | Each broken row listed with its reason, no red error text |
| Missing file | `python src\main.py data\no_such_file.csv` | Friendly "file not found" message |
| Missing column | See below | Friendly message about the missing column |
| Clean text | Temporarily print one messy row's `clean_text`, then remove the print | Lowercase, single spaces, no punctuation |
| Types | Temporarily print `type()` of `priority_score` and `word_count`, then remove the prints | `int` for both |
| Original kept | Check the displayed complaint of a messy row | Original wording and capitals still there |

Missing-column test:
```
(Get-Content data\raw\complaints.csv) -replace "customer_name","name" | Set-Content tests\fixtures\temp_bad_header.csv
python src\main.py tests\fixtures\temp_bad_header.csv
Remove-Item tests\fixtures\temp_bad_header.csv
```
