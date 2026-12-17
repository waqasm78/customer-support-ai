# Test Log

Manual tests from Ticket 4. Re-run them on your own PC before you tick them.

| # | Test | What I did | Expected | Actual | Pass/Fail |
|---|---|---|---|---|---|
| 1 | Normal run | `python src\main.py`, then `Get-Content data\processed\python_summary.txt` | Summary printed and saved, same text | Same text in both | Pass |
| 2 | Assigned counts | Hand count of `complaints.csv` by category | 5, 5, 5, 5, 4 as in the summary | Matches | Pass |
| 3 | Python counts | Counted `python_category` in `python_results.csv` | Same as summary, total 24 | Payment 6, Delivery 5, Account 4, Service 4, Needs Review 4, Defect 1 = 24 | Pass |
| 4 | Priority counts | Hand count of assigned and Python priority | Same as summary, total 24 | Assigned 8/9/7. Python 6/7/11 | Pass |
| 5 | Row count | Rows in `python_results.csv` | 24 | 24 | Pass |
| 6 | Outputs recreated | Deleted `data\processed\*`, ran the script | Both files come back | Both files back | Pass |
| 7 | Bad records | `python src\main.py tests\fixtures\bad_records_test.csv` | Bad rows reported, summary shows skipped count | 5 skipped with reasons, summary says 5 skipped | Pass |
| 8 | Missing file | `python src\main.py data\no_such_file.csv` | Friendly message, no traceback | "Could not find file", no traceback | Pass |
| 9 | Empty data | Header-only CSV | `Loaded 0 valid records`, zero counts, no crash | Zero counts, no crash | Pass |
| 10 | Missing column | CSV with `customer_name` renamed | Friendly message, no traceback | "missing column: customer_name" for each row | Pass |
| 11 | Same every time | Two runs, compared the output | No difference | Identical | Pass |
| 12 | Spot-check | Read 7 rows of `python_results.csv` | Sensible, or explainable | See notes below | Pass |

## Spot-check notes

- C001: Payment Issue and High. Correct.
- C003 (kettle sparked): Needs Review. No Product Defect word in the text. Expected limit of keyword rules.
- C013 (phone charger): Payment Issue and Low. The word "charge" is found inside "charger", and no priority word appears. Wrong, but explainable.
- C016 and C023: Python priority is Moderate where I set Low ("later", "wrong" words). Explainable.
- C021: Delivery Delay and High. Correct.
- C024 (dented box): Needs Review. No keyword matches.

Wrong answers are findings for Ticket 7, not bugs. Keyword and priority words are frozen from now on.
