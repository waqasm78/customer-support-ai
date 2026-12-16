# Tickets: AI-Powered Customer Support and Issue Management System

Built from `docs/PRD.md` and `docs/IMPLEMENTATION_PLAN.md`. Do the tickets in order. Each ticket ends with a commit and a push.

## Ticket list

| # | Ticket | Depends on |
|---|---|---|
| 1 | Create and validate the synthetic dataset | Repo set up (plan Stages 0–1) |
| 2 | Load, validate and clean complaint records | 1 |
| 3 | Classify categories and priorities with Python rules | 2 |
| 4 | Calculate statistics and create the Python summary | 3 |
| 5 | Prepare ChatGPT prompts and save AI analysis | 1, 4 |
| 6 | Create structured AI JSON and response suggestions | 5 |
| 7 | Compare Python and AI classifications and select critical issues | 4, 5, 6 |
| 8 | Generate management report and workflow documentation | 7 |
| 9 | Add tests, perform final review and prepare submission | 1–8 |

## Shared rules

- Windows, VS Code terminal (PowerShell). Use `py` instead of `python` if `python` doesn't work.
- Python standard library only. No `pip install`, no paid tools, no API, no database.
- All data is fictional. Never paste real customer data into any AI tool.
- ChatGPT Free does the required AI analysis. Claude Free (or ChatGPT) may only explain error messages or concepts. Write your own code and complaints, and be able to explain every line.
- Each ticket's tests are manual commands you run and tick. Automated `unittest` tests come in Ticket 9.
- Don't change files owned by an earlier ticket unless the ticket says "Edit".

## Where files go (project folder structure)

| What | Folder |
|---|---|
| `complaints.csv` (the original data) | `data/raw/` |
| Files the Python script creates (`python_results.csv`, `python_summary.txt`, `comparison.csv`) | `data/processed/` |
| Test files (`bad_*_test.*`, temporary test files) | `tests/fixtures/` (new subfolder) |
| Unit tests (`test_*.py`) | `tests/` |
| Python code | `src/` |
| Prompts and the batch input files sent to ChatGPT | `ai/prompts/` |
| ChatGPT raw replies, `chatgpt_results.csv`, `ai_analysis.json`, `validation_log.md` | `ai/outputs/` |
| PRD, plan, data notes, classification rules, workflow, test log, final checklist | `docs/` |
| These tickets | `docs/tickets/` |
| Comparison notes, critical issues, action plan, management report | `reports/` |
| Evidence screenshots (optional) | `screenshots/` |
| `README.md`, `.gitignore` | Project root |

Rule of thumb: `data/raw` is never changed by the program, and `data/processed` is made by the program. Git ignores empty folders until they contain a file.

## Code layout

| File | Created in | Job |
|---|---|---|
| `src/config.py` | Ticket 2 (keywords added in 3) | Allowed categories, priorities, scores, keyword lists, paths |
| `src/loader.py` | 2 | Load, validate, clean, sort, group, display |
| `src/classifier.py` | 3 | Category, priority and urgent rules |
| `src/stats.py` | 4 | Counts, summary, saving Python outputs |
| `src/ai_json.py` | 6 | Load and check the AI JSON file |
| `src/comparison.py` | 7 | Load AI CSV, match, compare, agreement |
| `src/main.py` | 2 (grows each ticket) | Entry point that calls the modules |

The PRD says to aim for about 200 lines per file and to split when needed. This split keeps each file small and each ticket separate. Run everything with `python src\main.py`.

## Optional command-line paths (always in this order)

1. complaints CSV (default `data\raw\complaints.csv`)
2. ChatGPT results CSV (default `ai\outputs\chatgpt_results.csv`)
3. AI JSON (default `ai\outputs\ai_analysis.json`)

## Small changes from the PRD and plan

1. **Python priority.** Ticket 3 gives Python a simple rule-based `python_priority` (High, Moderate, Low), in addition to the PRD's urgent flag. The dataset's priority stays your own label.
2. **JSON for tasks 3–7.** The PRD keeps these as text. Ticket 6 also stores them as JSON so Python can check the structure and IDs. Classification and urgency still travel by CSV.
3. **Several modules** instead of one script (see the layout above).
4. **`unittest`** (standard library) is added in Ticket 9. The PRD says no test framework is needed, and doesn't forbid one.
5. **`reports/critical_issues.md`** is new (Ticket 7). `reports/action_plan.md` is created in Ticket 8.

Nothing in the PRD is removed or weakened. Add one line to `docs/PRD.md` noting these changes before you submit.

## Which ticket covers which PRD acceptance criteria

| PRD criteria | Ticket |
|---|---|
| 1–6 Data | 1 |
| 7–11, 14, 15 Python load, organise, display, clean, errors | 2 |
| 12 Classification | 3 |
| 10 (float), 13, 16, 17 Types, functions, counts, summary | 2–4 |
| 18 Script runs without errors | 2, 3, 4, 9 |
| 19, 21, 23–25 AI prompts and CSV | 5 |
| 20, 22 AI tasks and validation (replies, analysis) | 5, 6 |
| 26–27 Python loads and matches AI CSV | 7 |
| 28–31 Comparison, reasons, critical issues | 7 |
| 32–33 Action plan and report | 8 |
| 34–40 Tools, README, GitHub, privacy, no code in PRD, explanation | 9 |
