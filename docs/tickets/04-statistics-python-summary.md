# Ticket 4: Calculate statistics and create the Python summary

Status: To do
Estimate: 3 hours
Dependencies: Ticket 3.
PRD links: Processing Rules 9–11, Acceptance Criteria 10 (float), 13, 16, 17, 18, Testing Decisions.

## Purpose

Count the results, write a summary, save the Python output files, and prove the whole Python part works. After this ticket the Python rules are frozen, so the later comparison with ChatGPT is fair.

## Files

| Action | File | Job |
|---|---|---|
| Create | `src/stats.py` | Counts, summary text, saving outputs |
| Edit | `src/main.py` | Call the stats functions |
| Create (by the script) | `data/processed/python_results.csv` | One row per complaint with Python results |
| Create (by the script) | `data/processed/python_summary.txt` | The summary |
| Create | `docs/test_log.md` | Table of manual test results |

## Steps

1. Create the files:
   ```
   New-Item src\stats.py, docs\test_log.md -ItemType File
   ```
2. In `stats.py`, write:
   - `count_by(records, field)`: returns a dictionary of counts (for example category name to number).
   - `count_pairs(records, field1, field2)`: counts for combinations such as category and priority.
   - `most_common(counts)`: returns the name with the highest count (if tied, return all tied names).
   - `average(values)`: returns a `float`. If the list is empty it returns `0.0` and doesn't crash (catch `ZeroDivisionError` or check first).
   - `build_summary(valid, skipped, ...)`: returns text with: total loaded, total skipped, counts per assigned category, counts per Python category, counts per assigned priority, counts per Python priority, most common category, number of urgent complaints, average words per complaint (1 decimal), and the percentage of `Needs Review` (a float).
   - `save_results(records, summary_text, folder)`: creates the `data/processed` folder if it is missing, writes `python_results.csv` with the `csv` module (columns: `customer_id`, `customer_name`, `query_category`, `complaint_priority`, `python_category`, `python_priority`, `urgent`, `word_count`) and writes the summary text to `python_summary.txt`.
3. In `main.py`, after classification call `build_summary`, print it, and call `save_results`.
4. Run the tests below. Fill in `docs/test_log.md` as a table: test, what you did, expected, actual, pass or fail.
5. Tune keywords or priority words if needed. Then **freeze** them: from now on don't change `config.py` word lists.
6. Commit:
   ```
   git add .
   git commit -m "Add statistics, summary and Python output files"
   git push
   ```

## Acceptance criteria

- [ ] The summary shows every item listed in step 2 (`build_summary`).
- [ ] Category counts add up to the number of valid records (24), and so do priority counts.
- [ ] `python_summary.txt` has the same content that was printed.
- [ ] `python_results.csv` has 24 rows and the columns listed above.
- [ ] A header-only CSV produces zero counts and doesn't crash.
- [ ] The code uses `int`, `float`, `str`, `list` and `dict`, at least three explicit type conversions, at least six functions across `src/`, and arithmetic operators.
- [ ] Running from the VS Code terminal finishes with no uncaught errors.
- [ ] `docs/test_log.md` has all tests marked pass.
- [ ] Word lists are frozen and committed.

## Tests

| Check | Command | Expected |
|---|---|---|
| Normal run | `python src\main.py` then `Get-Content data\processed\python_summary.txt` | Summary printed and saved, same text |
| Assigned counts | `Import-Csv data\raw\complaints.csv \| Group-Object query_category \| Select-Object Name, Count` | Same as the summary |
| Python counts | `Import-Csv data\processed\python_results.csv \| Group-Object python_category \| Select-Object Name, Count` | Same as the summary, total 24 |
| Row count | `(Import-Csv data\processed\python_results.csv).Count` | `24` |
| Outputs recreated | `Remove-Item data\processed\* -Recurse` then `python src\main.py` | `python_results.csv` and `python_summary.txt` are back |
| Bad records | `python src\main.py tests\fixtures\bad_records_test.csv` | Bad rows reported, summary shows skipped count |
| Missing file | `python src\main.py data\no_such_file.csv` | Friendly message, no traceback |
| Empty data | `Get-Content data\raw\complaints.csv -TotalCount 1 \| Set-Content tests\fixtures\temp_header_only.csv` then `python src\main.py tests\fixtures\temp_header_only.csv` then `Remove-Item tests\fixtures\temp_header_only.csv` | `Loaded 0 valid records`, zero counts, no crash |
| Same every time | Run twice into `run1.txt` and `run2.txt`, then `Compare-Object (Get-Content run1.txt) (Get-Content run2.txt)`, then delete both | Nothing printed |
| Spot-check | Read 5 rows of `python_results.csv` against the complaint text | Sensible, or explainable |
