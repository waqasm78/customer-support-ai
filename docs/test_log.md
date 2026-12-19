# Test Log

## Part 1: Manual tests from Ticket 4

Re-run them on your own PC before you tick them.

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

## Part 2: Automated tests (Ticket 9)

Command: `python -m unittest discover -s tests -v`

| File | Tests | What it covers |
|---|---|---|
| `test_loader.py` | 10 | Valid row; empty name, bad category, bad priority, duplicate ID, short text, missing column; `clean_text`; original unchanged; `add_fields` integers |
| `test_classifier.py` | 9 | Payment sentence; tie and no keywords give Needs Review; High, Moderate, Low; `is_urgent` three cases |
| `test_stats.py` | 9 | `count_by` total; `most_common` (one, tie, empty); `average` (empty, known, float); `percentage` |
| `test_comparison.py` | 10 | Unknown ID, duplicate ID, bad category, bad urgency, capitals and spaces; `agreement` 100, 0, mixed, n/a |
| `test_ai_json.py` | 9 | Good structure; missing key, unknown ID, bad expectation, empty reply, one-ID concern, missing complaint; risky phrase and safe reply |
| **Total** | **47** | Result: `Ran 47 tests ... OK` |

Tests use small made-up records inside each test. None of them read the real data files.

## Part 3: Manual tests from Tickets 1 to 8, re-run on the final code

"Checked" means I ran the same check in Python on the final files. Rows marked "Run on PC" are PowerShell commands that I could not run, so run them yourself and then tick them.

| Ticket | Test | Expected | Result |
|---|---|---|---|
| 1 | 24 rows, unique IDs, five columns per line | 24, none repeated, no bad lines | Checked: pass |
| 1 | Category counts / priority counts | 5,5,5,5,4 / 8 High, 9 Moderate, 7 Low | Checked: pass |
| 1 | Name 2-50 and text 20-400 characters | No bad rows | Checked: pass |
| 1 | Messy complaints | C004, C014, C021 | Checked: pass |
| 1 | Same checks as PowerShell commands | Nothing printed / counts as above | Run on PC |
| 2 | `python src\main.py` | `Loaded 24 valid records. Skipped 0.` | Checked: pass |
| 2 | Bad records file | 5 skipped with reasons, no traceback | Checked: pass (C102, C103, C104, C101 duplicate, C106) |
| 2 | Missing file | `Could not find file`, no traceback | Checked: pass |
| 3 | Same output on two runs | No difference | Checked: pass |
| 4 | Summary matches `python_summary.txt` | Same text | Checked: pass |
| 4 | `python_results.csv` rows | 24 | Checked: pass |
| 5 | `chatgpt_results.csv`: 24 rows, four columns, all IDs present | Clean | Checked: pass |
| 5 | CSV values equal the three raw batch files | Identical | Checked: pass (24 of 24) |
| 5 | Raw files committed before the log and CSV | Only the "raw responses" commit | Run on PC: `git log --oneline -- ai\outputs\batch1_raw.txt` |
| 6 | Good JSON file | No problems, 24 complaints | Checked: pass |
| 6 | `bad_ai_json_test.json` | 5 problems (C021 expectation, C023 empty reply, C999, C004 missing, one-ID concern) | Checked: pass |
| 6 | `bad_ai_json_syntax_test.json` | "Not valid JSON" with line and column | Checked: pass |
| 6 | Missing JSON file | Friendly message | Checked: pass |
| 6 | JSON complaints equal the three raw reply batches | Identical | Checked: pass (24 of 24) |
| 7 | Comparison rows | 24 | Checked: pass |
| 7 | Hand count: Python vs ChatGPT "yes" rows | 17 of 24 = 70.8% | Checked: pass |
| 7 | Agreement printed | 75.0 / 95.8 / 70.8 / 83.3 | Checked: pass |
| 7 | `bad_ai_results_test.csv` | Billing, Critical, duplicate C001, C999 reported; C002, C004, C024 missing | Checked: pass |
| 7 | Missing AI file | Friendly message | Checked: pass |
| 7 | Mismatch rows equal rows in `comparison_notes.md` | 7 | Checked: pass |
| 8 | Management report length | About 400-800 words | Checked: pass (564 words) |
| 8 | Action plan | 3 rows | Checked: pass |
| 9 | `python src\main.py data\raw\complaints.csv ai\outputs\chatgpt_results.csv ai\outputs\ai_analysis.json` | No uncaught errors | Checked: pass |

## Part 4: Still to do on your PC

- Run `python -m unittest discover -s tests -v` and confirm `OK`.
- Run the PowerShell commands marked "Run on PC".
- Do the fresh clone test from Ticket 9, step 8.
