# Workflow

All data is fictional. AI output is a draft that a person must check.

## The 12 steps

| # | Step | File it produces |
|---|---|---|
| 1 | Write 24 fictional complaints | `data/raw/complaints.csv` |
| 2 | Run Python: load, check, clean, classify, count | Screen output |
| 3 | Python saves its results | `data/processed/python_results.csv`, `data/processed/python_summary.txt` |
| 4 | Paste the complaints into ChatGPT, without labels, in new chats | `ai/prompts/batch1_input.txt` to `batch3_input.txt` |
| 5 | Save ChatGPT's raw answers, unedited | `ai/outputs/batch1_raw.txt` to `batch3_raw.txt`, `analysis_raw.txt`, `replies_raw.txt`, `analysis_json_raw.txt` |
| 6 | Check every answer against the complaints | `ai/outputs/validation_log.md` |
| 7 | Copy ChatGPT's category and urgency into a CSV (format fixes only) and merge the JSON | `ai/outputs/chatgpt_results.csv`, `ai/outputs/ai_analysis.json` |
| 8 | Run Python again: it matches the AI rows by Customer ID and compares | `data/processed/comparison.csv` |
| 9 | Explain every difference | `reports/comparison_notes.md` |
| 10 | Pick the three critical issues | `reports/critical_issues.md` |
| 11 | Write the action plan and the management report | `reports/action_plan.md`, `reports/management_report.md` |
| 12 | Commit often and push to GitHub with a README | Git history, `README.md` |

## Data flow

1. `complaints.csv` goes into Python. Python gives `python_results.csv` and `python_summary.txt`.
2. The batch input files (ID and text only) go into ChatGPT. ChatGPT gives raw answers. I check them and turn them into `chatgpt_results.csv` and `ai_analysis.json`.
3. Python reads `complaints.csv` and `chatgpt_results.csv` and builds `comparison.csv`.
4. I use `python_summary.txt`, `comparison.csv` and the validation log to write the notes, the critical issues, the action plan and the report.

```mermaid
flowchart TD
    A[complaints.csv] --> B[Python: load, check, clean, classify, count]
    B --> C[python_results.csv and python_summary.txt]
    A --> D[Batch input files: ID and text only]
    D --> E[ChatGPT in new chats]
    E --> F[Raw answers saved unedited]
    F --> G[I check them: validation_log.md]
    G --> H[chatgpt_results.csv and ai_analysis.json]
    C --> I[Python comparison]
    H --> I
    I --> J[comparison.csv]
    J --> K[comparison_notes.md]
    K --> L[critical_issues.md]
    L --> M[action_plan.md and management_report.md]
```

## Manual and automatic steps

**Manual (done by me):**
- Writing the complaints.
- Pasting them into ChatGPT and saving the raw answers.
- Checking the answers and writing the validation log.
- Building `chatgpt_results.csv` and `ai_analysis.json`.
- Writing the comparison notes, critical issues, action plan and report.

**Automatic (`python src\main.py` does these):**
- Loading and checking the complaints.
- Cleaning, classifying and counting.
- Saving `python_results.csv` and `python_summary.txt`.
- Checking the ChatGPT CSV, matching it and saving `comparison.csv`.
- Checking the AI JSON file.

## How to re-run

Run these in the VS Code terminal from the project folder. Use `py` instead of `python` if `python` does not work.

Full run (summary, comparison and JSON check):
```
python src\main.py data\raw\complaints.csv ai\outputs\chatgpt_results.csv ai\outputs\ai_analysis.json
```

Python part only, with the default files:
```
python src\main.py
```

Check the outputs came back:
```
Get-Content data\processed\python_summary.txt
(Import-Csv data\processed\python_results.csv).Count
(Import-Csv data\processed\comparison.csv).Count
```
Both counts should be `24`.

Bad-data tests, which should report the problems with no red error text:
```
python src\main.py tests\fixtures\bad_records_test.csv
python src\main.py data\raw\complaints.csv tests\fixtures\bad_ai_results_test.csv
python src\main.py data\raw\complaints.csv ai\outputs\chatgpt_results.csv tests\fixtures\bad_ai_json_test.json
python src\main.py data\raw\complaints.csv ai\outputs\chatgpt_results.csv tests\fixtures\bad_ai_json_syntax_test.json
```

Missing-file tests, which should print a friendly message:
```
python src\main.py data\no_such_file.csv
python src\main.py data\raw\complaints.csv ai\none.csv
```

The automated `unittest` tests are added in Ticket 9.
