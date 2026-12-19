# Customer Support and Issue Management System

A beginner-level Python and AI assessment project. A Python script loads, cleans, classifies and counts customer complaints. ChatGPT Free analyses the same complaints by hand. Python then compares the two, and the checked results become a short management report.

**All data is fictional. AI output is a draft that a person must check.**

## Tools used

Python standard library, VS Code, ChatGPT Free, Git and GitHub. No paid API, no API key, no extra packages.

## Folder structure

```
data/raw/          complaints.csv (the original data)
data/processed/    files the script creates
src/               main.py, config.py, loader.py, classifier.py, stats.py,
                   ai_json.py, comparison.py
tests/             unit tests
tests/fixtures/    broken files used to test error handling
ai/prompts/        prompts and the batch input files sent to ChatGPT
ai/outputs/        ChatGPT raw replies, chatgpt_results.csv, ai_analysis.json,
                   validation_log.md
docs/              PRD, plan, data notes, classification rules, workflow,
                   test log, final checklist
docs/tickets/      the nine tickets
reports/           comparison notes, critical issues, action plan,
                   management report
```

## How to run

Use `py` instead of `python` if `python` does not work. Run from the project folder.

Full run (summary, comparison with ChatGPT, JSON check):

```
python src\main.py data\raw\complaints.csv ai\outputs\chatgpt_results.csv ai\outputs\ai_analysis.json
```

Python part only:

```
python src\main.py
```

Run the tests:

```
python -m unittest discover -s tests -v
```

## Output files

| File | What it holds |
|---|---|
| `data/processed/python_results.csv` | One row per complaint with the Python category, priority and urgent flag |
| `data/processed/python_summary.txt` | Totals, counts per category and priority, urgent count |
| `data/processed/comparison.csv` | Assigned, Python and ChatGPT labels side by side |
| `ai/outputs/chatgpt_results.csv` | ChatGPT's category and urgency, as given |
| `ai/outputs/ai_analysis.json` | ChatGPT's replies, expectations, concerns and recommendations |
| `ai/outputs/validation_log.md` | My check of every ChatGPT answer |
| `reports/management_report.md` | The report for the manager |

## Workflow

1. Write 24 fictional complaints.
2. Run Python: load, check, clean, classify, count and save.
3. Paste the complaints into ChatGPT without labels and save the raw answers.
4. Check every answer against the complaints (validation log).
5. Copy ChatGPT's category and urgency into a CSV and merge the JSON.
6. Run Python again to compare Python, ChatGPT and my labels.
7. Explain the differences, pick three critical issues, write the action plan and report.

More detail is in `docs/workflow.md`.

## Known limits

- Only 24 fictional complaints, so the numbers are not statistics.
- Python only counts keywords. It cannot read meaning.
- The keyword lists were frozen before the AI work.
- I wrote both the complaints and the labels, which may bias the comparison.
- ChatGPT can be wrong and may answer differently on another run.
