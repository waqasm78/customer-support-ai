# Spec: AI-Powered Customer Support and Issue Management System (Technical Readiness Assessment)

Status: ready-for-agent

## Problem Statement

A support team gets many written complaints. Reading them one by one is slow, and it is hard to see which problems keep coming back or which ones are urgent. Different people also label the same complaint differently, so the numbers can't be trusted.

This project shows a small, beginner-level way to fix that. A Python script organises and counts the complaints using simple rules. ChatGPT reads the same complaints and gives its own view. We then compare the two, check the AI against the original text, and turn the result into a short management report.

## Solution

A small local project with three parts:

1. **Python part.** Loads at least 20 self-created, fictional complaints from a CSV file, organises and displays them, cleans the text, classifies each complaint with keyword rules, counts categories and prints a summary.
2. **ChatGPT part.** The same complaints are pasted into ChatGPT Free by hand. It classifies them on its own, finds urgency, recurring concerns, customer expectations, improvement areas and recommendations, and writes a suggested response for each complaint.
3. **Combined part.** ChatGPT's category and urgency answers are saved by hand into a CSV file, which Python loads and matches to the complaints by Customer ID. Python and ChatGPT results are compared side by side, differences are explained, the AI output is checked against the source complaints, three critical issues are chosen, and an action plan and management report are written.

Everything runs on free local tools: Python standard library, VS Code, ChatGPT Free, Git and GitHub. No paid API and no API key.

## Users

- **Support analyst (the student).** Runs the script, uses ChatGPT, checks the results and writes the report.
- **Support manager.** Reads the management report and decides what to fix first. Not technical.
- **Assessor.** Checks that every assignment requirement is met and that the student can explain how it works.

## Scope

In scope:

- At least 20 self-created customer complaint records (target 24) with the five required fields.
- Categories: payment issues, delivery delays, product defects and customer service, with account problems as an extra.
- Priorities: High, Moderate and Low.
- Python: load and organise records, display records, data types and type conversions, string cleaning, complaint classification, conditions, loops, functions, operators, exception handling, category counts and a summary.
- ChatGPT (manual, free): analyse complaints, classify them independently, identify urgency, recurring concerns, customer expectations, improvement areas, recommendations and suggested responses.
- Integration: compare Python and AI classifications, explain differences, check AI results against the source complaints, identify three critical issues, prepare an action plan and create a management report.
- Free local tools only: Python standard library, VS Code, ChatGPT Free, Git and GitHub.

What is not in scope is listed under Out of Scope.

## User Stories

1. As an analyst, I want a CSV file with at least 20 complaints that I wrote myself, so that I have enough data to analyse.
2. As an analyst, I want every complaint to have a Customer ID, customer name, query category, priority and written complaint, so that records are complete.
3. As an analyst, I want the data to cover payment issues, delivery delays, product defects, customer service and account problems, so that the test is realistic.
4. As an analyst, I want priorities limited to High, Moderate and Low, so that urgency is easy to compare.
5. As an analyst, I want Python to load the file and organise the records into a list of dictionaries, sorted by priority and grouped by category, so that they are easy to work with.
6. As an analyst, I want Python to display all records in a readable table, so that I can check the data by eye.
7. As an analyst, I want extra spaces and odd capitalisation cleaned from the text, so that matching works properly.
8. As an analyst, I want text values converted to suitable types (priority to a number, text length to an integer, percentages to decimals), so that I can compare and count them.
9. As an analyst, I want Python to classify each complaint from its text using keywords, so that I get a rule-based category.
10. As an analyst, I want Python to count complaints per category and per priority, so that I can see the big picture.
11. As an analyst, I want the script to handle a missing file or bad row without crashing, so that errors are clear and easy to fix.
12. As an analyst, I want Python to print and save a summary, so that I can use it in the report.
13. As an analyst, I want ChatGPT to classify the complaints without seeing my labels or Python's results, so that its answer is independent.
14. As an analyst, I want ChatGPT to identify urgency, recurring concerns, customer expectations, improvement areas and recommendations, so that I get deeper insight.
15. As an analyst, I want ChatGPT to write a suggested response for every complaint, so that the support team has ready drafts.
16. As an analyst, I want to check each ChatGPT answer against the original complaint, so that I don't trust wrong output.
17. As an analyst, I want ChatGPT to return its category and urgency answers in a fixed table format, so that I can save them as a CSV file.
18. As an analyst, I want Python to load that CSV and match each row to a complaint by Customer ID, so that the comparison is built automatically.
19. As an analyst, I want a comparison of the assigned category, Python category and ChatGPT category, so that I can see where they differ.
20. As an analyst, I want a short explanation for every difference, so that I understand why it happened.
21. As a manager, I want three critical issues clearly named, so that I know what matters most.
22. As a manager, I want an action plan with owners and timeframes, so that I know what happens next.
23. As a manager, I want a one-to-two page report in plain English, so that I can read it quickly.
24. As an assessor, I want the work on GitHub with a clear README that lists the free tools used, so that I can follow and run it.
25. As an assessor, I want the solution to be simple enough for the student to explain, so that I can confirm they understand it.

## Data Fields

Each complaint is one row in `data/raw/complaints.csv`. All five fields are required.

| Field | Type in Python | Rule | Example |
|---|---|---|---|
| `customer_id` | string | Required, unique, format `C` + 3 digits | `C007` |
| `customer_name` | string | Required, 2–50 characters, fictional | `Ayesha Raza` |
| `query_category` | string | Required, one of the five categories | `Delivery Delay` |
| `complaint_priority` | string | Required, one of High, Moderate, Low | `High` |
| `complaint_text` | string | Required, 20–400 characters, written by the student | `My order was due last week and still has not arrived.` |

Fields Python adds while working (not stored in the CSV unless saved as output):

- `clean_text` (string): lowercase, trimmed, single spaces.
- `priority_score` (int): High = 3, Moderate = 2, Low = 1.
- `word_count` (int): number of words in the complaint.
- `python_category` (string): category chosen by the keyword rules.
- `python_priority` (string): High, Moderate or Low, chosen by the priority rules.

ChatGPT results file, `ai/outputs/chatgpt_results.csv` (saved by hand, one row per complaint):

| Field | Type in Python | Rule | Example |
|---|---|---|---|
| `customer_id` | string | Must match a Customer ID in `complaints.csv` | `C007` |
| `ai_category` | string | One of the five categories | `Delivery Delay` |
| `ai_urgency` | string | High, Moderate or Low | `High` |
| `ai_reason` | string | One short line, no commas | `Order is two weeks late with no update` |

## Categories

| Category | Meaning |
|---|---|
| Payment Issue | Double charge, failed payment, wrong amount, refund not received |
| Delivery Delay | Late, missing or lost order, no tracking update |
| Product Defect | Broken, faulty, wrong item, poor quality |
| Customer Service | Rude, slow or unhelpful support, no reply |
| Account Problem (extra) | Can't log in, password reset, account locked, wrong details |

Python may also output **Needs Review** when no keyword matches or two categories tie.

## Priorities

| Priority | When to use |
|---|---|
| High | Money lost, order or service completely blocked, safety concern, customer threatens to leave |
| Moderate | Real problem but the customer can still manage for now |
| Low | Minor inconvenience, question or suggestion |

## Dataset Plan

- 24 fictional complaints, written by the student. They are not copied from real customers or from the internet.
- About 5 each for the four required categories and 4 for Account Problem.
- Priority mix: roughly 8 High, 9 Moderate, 7 Low.
- At least 4 complaints should be deliberately mixed or unclear (for example, a late delivery that also mentions rude support) so that Python and ChatGPT can disagree and there is something to explain.
- At least 2 complaints should have messy spacing or capitals, to prove the cleaning step works.
- A second small file, `tests/fixtures/bad_records_test.csv`, holds a few broken rows (missing field, invalid priority, duplicate ID) for testing error handling.
- A third small file, `tests/fixtures/bad_ai_results_test.csv`, has a few broken ChatGPT rows (unknown ID, duplicate ID, invalid category, invalid urgency) and leaves out one complaint, for testing the comparison step.

## Processing Rules (Python)

1. **Load.** Read `complaints.csv` with the `csv` module into a list of dictionaries.
2. **Validate.** Skip any row with a missing field, an invalid category, an invalid priority or a duplicate ID. Report each skipped row and the reason. Do not crash.
3. **Clean.** Strip leading and trailing spaces, collapse repeated spaces, make a lowercase copy for matching and remove punctuation from the matching copy only. Original text is kept for display.
4. **Convert types.** Priority text to a number (`priority_score`), text length to an integer (`word_count`), counts to integers, percentages to decimals. The Customer ID stays a string.
5. **Organise.** Keep records in a list of dictionaries. Sort them by `priority_score` from highest to lowest, then by Customer ID. Also group them into a dictionary of lists by category.
6. **Display.** Print the sorted records in a readable table (ID, name, category, priority, shortened complaint).
7. **Classify.** For each cleaned complaint, count how many keywords from each category appear. The category with the most matches wins. A tie or zero matches gives Needs Review. Keyword lists sit at the top of the script so they are easy to read and change.
8. **Urgency flag.** Mark a complaint as urgent if it contains words such as "urgent", "immediately", "charged twice", "fraud" or "still waiting", or if its priority is High. Also give each complaint a `python_priority`: High if it contains a High word, otherwise Moderate if it contains a Moderate word, otherwise Low.
9. **Count.** Count complaints per category, per priority and per category-priority pair.
10. **Summary.** Print and save: total records loaded, records skipped, counts per category and priority, most common category, number of urgent complaints.
11. **Structure.** Use at least six functions with one job each (for example load, validate, clean, classify, count, summarise). Use `if`/`elif`/`else` conditions and `for` loops. Use arithmetic, comparison, logical (`and`, `or`, `not`) and membership (`in`) operators. Handle errors with `try/except` for at least `FileNotFoundError`, `ValueError` and `KeyError`.
12. **Load ChatGPT results.** Read `ai/outputs/chatgpt_results.csv` the same way as the complaints file. Trim spaces and match category and urgency without caring about capital letters.
13. **Validate ChatGPT rows.** Report and skip any row with an unknown ID, a duplicate ID, an invalid category or an invalid urgency. List every complaint that has no ChatGPT row as "Missing AI result". Don't crash.
14. **Match.** Look up each complaint's ChatGPT row by Customer ID (a dictionary keyed by ID).
15. **Compare.** Save `data/processed/comparison.csv` and print the number of mismatches and the agreement percentage for each pair.

## AI Tasks (ChatGPT Free)

Give ChatGPT the complaints in batches of about 8 (free plan limits may apply). For the classification task, start a new chat and **do not include** the assigned category, the priority or Python's category, so the answer is independent. Ask it to:

1. Classify every complaint into one of the five categories.
2. Rate the urgency (High, Moderate, Low) and give a one-line reason.
3. Identify recurring concerns across complaints.
4. State what the customer expects (refund, replacement, apology, fix).
5. Name the areas where the business should improve.
6. Give practical recommendations.
7. Write a short, polite suggested reply (2–3 sentences) for **every** complaint.

Prompt rules:

- Tell ChatGPT to use only the text provided and to quote the Customer ID in every answer.
- Ask for a table so the output is easy to copy.
- Save every prompt and every response in `ai/` as a text file, with the date and batch number.

### How ChatGPT output enters Python

Python never talks to ChatGPT. The only link is a CSV file that you copy over by hand.

1. For tasks 1 and 2, ask ChatGPT for a plain table with exactly these columns: `customer_id`, `ai_category`, `ai_urgency`, `ai_reason`. Tell it to use the exact category names and the words High, Moderate and Low, and to avoid commas in the reason.
2. Save each raw response unchanged in `ai/` (for example `ai/outputs/batch1_raw.txt`).
3. Check the answers against the source complaints and write the result in `ai/outputs/validation_log.md`.
4. Copy the rows into `ai/outputs/chatgpt_results.csv` (header line once, then one row per complaint).
5. Keep ChatGPT's answers as it gave them, even when you think they are wrong. Only fix format problems, such as spelling of a category name or extra spaces, and note each fix in the log. Wrong answers are marked Corrected or Rejected in the log, not silently changed, so the comparison shows what the AI really did.
6. Tasks 3 to 7 (recurring concerns, expectations, improvement areas, recommendations, replies) are saved as text and also as JSON in `ai/outputs/ai_analysis.json`. Python checks the JSON structure and IDs. They go into the report and the action plan.

## Workflow

1. Create the 24 complaints in `complaints.csv`.
2. Run the Python script: load, validate, clean, classify, count, summarise.
3. Save the Python results to `data/processed/python_results.csv` and `data/processed/python_summary.txt`.
4. Paste complaints into ChatGPT (without labels) and run the AI tasks, asking for the fixed table for tasks 1 and 2.
5. Save the raw ChatGPT answers in `ai/`.
6. Check the answers against the source complaints and record the result in `ai/outputs/validation_log.md`.
7. Copy ChatGPT's category and urgency rows into `ai/outputs/chatgpt_results.csv` (format fixes only).
8. Run the Python comparison step: it loads both files, matches by Customer ID, reports problems, saves `data/processed/comparison.csv` and prints the agreement percentages.
9. Explain every difference in `reports/comparison_notes.md`.
10. Pick three critical issues.
11. Write the action plan and the management report.
12. Commit to Git often and push to GitHub with a README.

Suggested folders:

```
customer-support-ai/
  data/
    raw/         complaints.csv
    processed/   python_results.csv, python_summary.txt, comparison.csv
  src/           main.py, config.py, loader.py, classifier.py, stats.py,
                 ai_json.py, comparison.py
  tests/         test_loader.py, test_classifier.py, test_stats.py,
                 test_comparison.py, test_ai_json.py
    fixtures/    bad_records_test.csv, bad_ai_results_test.csv,
                 bad_ai_json_test.json, bad_ai_json_syntax_test.json
  ai/
    prompts/     prompts.md, batch1_input.txt, batch2_input.txt, batch3_input.txt,
                 all24_input.txt
    outputs/     batch1_raw.txt, batch2_raw.txt, batch3_raw.txt, analysis_raw.txt,
                 replies_raw.txt, analysis_json_raw.txt, chatgpt_results.csv,
                 ai_analysis.json, validation_log.md
  docs/          PRD.md, IMPLEMENTATION_PLAN.md, data_notes.md,
                 classification_rules.md, workflow.md, test_log.md,
                 final_checklist.md
    tickets/     00-index.md and tickets 01 to 09
  reports/       comparison_notes.md, critical_issues.md, action_plan.md,
                 management_report.md
  screenshots/   evidence screenshots (optional)
  README.md
  .gitignore
```

## Comparison and Critical Issues

**Comparison.** Python builds this from `complaints.csv` and `ai/outputs/chatgpt_results.csv` and saves it as `data/processed/comparison.csv`: one row per complaint with Customer ID, assigned category, Python category, ChatGPT category, Python matches assigned (yes/no), ChatGPT matches assigned (yes/no), Python matches ChatGPT (yes/no), assigned priority, Python priority, ChatGPT urgency, and whether ChatGPT urgency matches the assigned priority and the Python priority (yes/no). It also reports the agreement percentage for each pair. The written reasons for mismatches go in `reports/comparison_notes.md`.

**Explaining differences.** Each mismatch gets one short reason. Likely reasons:

- The complaint mentions more than one issue.
- The keyword list is missing a word the customer used.
- The customer used slang, sarcasm or indirect wording.
- ChatGPT understood context that keywords can't.
- ChatGPT made a mistake (hallucination or misreading).
- The original label was arguable.

**Three critical issues.** Choose by this simple rule, using Python's counts and ChatGPT's recurring concerns together: rank issues by (1) number of High-priority complaints, (2) how often the issue repeats, and (3) the damage to the customer (money lost, order blocked, trust lost). State the evidence (Customer IDs) for each issue.

**Action plan.** For each critical issue: action, owner (a role, such as Payments Team), timeframe (immediate, 30 days, 90 days) and a way to measure success.

**Management report** (`reports/management_report.md`, 1–2 pages): purpose, data used, key numbers, Python vs ChatGPT findings, three critical issues, action plan, limits of the analysis, next steps. Plain English, no code.

## Validation

**Data validation (Python).** Required fields present, ID unique and correctly formatted, category and priority in the allowed lists, text length in range.

**ChatGPT results file validation (Python).** Customer ID exists in the complaints file, no duplicate IDs, category and urgency are in the allowed lists, and every complaint has a row.

**AI validation (human).** For every ChatGPT answer, check it against the source complaint:

- All 24 IDs appear once, and no invented IDs appear.
- The category and urgency make sense when you re-read the original complaint.
- Any quoted phrase really exists in the complaint.
- Recurring concerns are backed by at least two complaints (list the IDs).
- Counts that ChatGPT gives match Python's counts. If they don't, Python's count is used.
- Suggested replies don't promise things the business didn't offer (such as a refund amount or date).

Mark each item **Verified**, **Corrected** (and note the fix) or **Rejected** in `ai/outputs/validation_log.md`.

## Privacy and Safety

- All data is fictional and self-created. No real names, phone numbers, emails, addresses, card numbers or order numbers.
- Never paste real customer data into ChatGPT Free, because it may be stored and reviewed.
- No API keys, passwords or personal files in the repository.
- Add a `.gitignore` for temporary and system files.
- The README states that the data is fictional and that AI output is a draft that must be checked by a person.

## Risks

| Risk | Effect | Handling |
|---|---|---|
| ChatGPT gives a wrong or invented answer | Bad conclusions in the report | Check every answer against the source and keep the validation log |
| ChatGPT answers differently each time | Hard to repeat results | Save the exact prompt and response used |
| Free plan limits or long input | Can't process all 24 at once | Use batches and note the batch number |
| Copy-paste mistakes when moving the table into the CSV (broken columns, extra commas) | Python can't read some rows | Fixed column format, no commas in the reason, Python reports bad rows |
| Keyword rules are too simple | Many wrong or "Needs Review" results | Treat this as a finding and explain it |
| Only 24 records | Results aren't statistically meaningful | State this clearly in the report |
| Student wrote both data and labels | Possible bias | Include mixed and unclear complaints on purpose |
| Messy Git history or missing files | Hard for assessor to follow | Commit after each step and write a clear README |
| Running out of time | Incomplete report | Follow the workflow order and finish the core steps first |

## Assumptions

- The student has Python 3 installed and uses VS Code, Git and a GitHub account.
- ChatGPT Free is available during the assessment.
- The student can write short, realistic complaints.
- English is the only language.
- One complaint belongs to one main category.
- Priority in the dataset is set by the student using the rules above, not predicted by Python.
- Python's job is category and priority classification, organising and counting. ChatGPT's job is deeper analysis.
- The link between ChatGPT and Python is a CSV file copied by hand. Nothing is automated.

## Implementation Decisions

- **Language and tools:** Python 3 with the standard library only (`csv`, `pathlib`, `re` if needed). Written and run in VS Code. Version control with Git, hosted on GitHub. ChatGPT Free is used in the browser by hand.
- **Storage:** plain CSV files. No database.
- **Code layout:** `src/main.py` is the entry point and calls small single-purpose modules (`config.py`, `loader.py`, `classifier.py`, `stats.py`, `ai_json.py`, `comparison.py`). Aim for under about 200 lines per file.
- **Keyword lists:** kept as named lists at the top of the script, one per category.
- **Classification rule:** most keyword matches wins. A tie or no match gives Needs Review.
- **Independence of the AI result:** ChatGPT classifies in a new chat and never sees the assigned category, the priority or Python's category.
- **Handoff:** ChatGPT's table is saved by hand as `ai/outputs/chatgpt_results.csv`, in ChatGPT's original wording apart from format fixes.
- **Source of truth for counts:** Python. If ChatGPT's counts differ, Python's are used.
- **Outputs:** `data/processed/python_results.csv`, `data/processed/python_summary.txt`, `data/processed/comparison.csv`, plus the Markdown files in `reports/` and `ai/`.
- **No application code in this PRD.** Code is written later, after the data and README.

## Acceptance Criteria

**Data**

1. `complaints.csv` has at least 20 valid records (target 24), all written by the student, none copied from real customers or the internet.
2. Every record has all five required fields.
3. Categories used include Payment Issue, Delivery Delay, Product Defect and Customer Service. Account Problem is optional.
4. Priority values are only High, Moderate or Low, and all three appear at least once.
5. All Customer IDs are unique and follow the format `C` + 3 digits.
6. At least 4 records are mixed or unclear, and at least 2 have messy spacing or capitalisation.

**Python**

7. The script loads the CSV and stores records as a list of dictionaries.
8. It organises the records: sorted by priority score from highest to lowest, and grouped by category.
9. It displays all records in a readable layout.
10. It uses `str`, `int`, `float`, `list` and `dict`, and at least three explicit type conversions (for example priority text to number, text length to integer, percentage to decimal).
11. It cleans strings (trim, collapse spaces, lowercase for matching).
12. It classifies every complaint into one of five categories or Needs Review.
13. It uses `if`/`elif`/`else` conditions, `for` loops, at least six functions, and arithmetic, comparison, logical and membership operators.
14. It uses `try/except` for at least `FileNotFoundError`, `ValueError` and `KeyError`. A missing file prints a clear message and doesn't crash.
15. Running with `bad_records_test.csv` skips each bad row and states the reason.
16. It counts complaints per category and per priority, and the counts add up to the number of valid records.
17. It prints and saves a summary with the items listed under Processing Rules.
18. Running the script from the VS Code terminal on `complaints.csv` finishes with no uncaught errors.

**ChatGPT**

19. ChatGPT classified all complaints in a new chat without being shown the assigned category, the priority or Python's category.
20. Responses cover all seven AI tasks, including a suggested reply for every complaint.
21. All prompts and responses are saved in `ai/`.
22. The validation log has an entry for every AI output, each checked against the source complaint and marked Verified, Corrected or Rejected.

**ChatGPT results file**

23. For tasks 1 and 2, ChatGPT was asked for a table with exactly the columns `customer_id`, `ai_category`, `ai_urgency`, `ai_reason`, and each raw response is saved in `ai/`.
24. `ai/outputs/chatgpt_results.csv` exists with that header and one row per complaint.
25. Its values match the raw ChatGPT output. Only format fixes were made, and each one is noted in the validation log.
26. Python loads the file and matches rows to complaints by Customer ID.
27. Running with `bad_ai_results_test.csv` reports the unknown ID, duplicate ID, invalid category, invalid urgency and the missing complaint, without crashing.

**Integration**

28. Python generates `data/processed/comparison.csv` with one row per record, showing assigned, Python and ChatGPT categories.
29. Python prints the agreement percentages, and they match a manual count of the table.
30. Every mismatch has a written reason.
31. Exactly three critical issues are named, each backed by Customer IDs.
32. The action plan has action, owner, timeframe and success measure for each issue.
33. The management report is 1–2 pages, in plain English, and includes the key numbers, the Python vs ChatGPT findings, the three critical issues, the action plan and the limits of the analysis.

**Project**

34. Only free local tools are used: Python standard library, VS Code, ChatGPT Free, Git and GitHub. No paid API, no API key, no paid plan and no extra packages.
35. The README lists these tools and explains how to run the project.
36. The repository is on GitHub with at least 5 meaningful commits.
37. The README states that the data is fictional and that AI output must be checked by a person.
38. No real personal data and no secrets are in the repository.
39. The PRD contains no application code.
40. The student can explain each step in simple words (see "Explain it" below).

## Testing Decisions

- Testing is mostly manual and beginner-friendly. A small set of `unittest` tests (standard library only, no extra packages) covers the key functions.
- Run the script on `complaints.csv` and compare the printed counts with a hand count.
- Run the script on `bad_records_test.csv` and confirm each bad row is reported.
- Rename the data file temporarily and confirm the missing-file message appears.
- Run the comparison with `bad_ai_results_test.csv` and confirm each bad row and the missing complaint is reported.
- Spot-check at least 5 Python classifications and 5 ChatGPT classifications against the original text.
- Re-run the script twice and confirm the results are identical.

## Out of Scope

- Web app, dashboard, database or login.
- Paid APIs, API keys, paid ChatGPT plans, or any online service beyond ChatGPT Free and GitHub.
- Any automatic link between ChatGPT and Python. The transfer is manual copy and paste.
- Training a machine learning model.
- Real customer data.
- Automatically sending replies to customers.
- Languages other than English.
- Sentiment libraries or any package outside the standard library.

## Changes Made During Ticket Planning

- Python also gives each complaint a rule-based `python_priority` (High, Moderate or Low), in addition to the urgent flag. The priority in the CSV stays the student's own label.
- ChatGPT's tasks 3–7 are also saved as JSON (`ai/outputs/ai_analysis.json`) and checked by Python. Classification and urgency still use `ai/outputs/chatgpt_results.csv`.
- The Python code is split into several small files in `src/`.
- Files are arranged in the project's own folder structure: `data/raw`, `data/processed`, `ai/prompts`, `ai/outputs`, `tests/fixtures` and `docs/tickets`.
- Small `unittest` tests (standard library only) are added in `tests/`.
- New files: `reports/critical_issues.md`, `docs/workflow.md`, `docs/final_checklist.md`, `docs/classification_rules.md`, `docs/test_log.md`, `docs/data_notes.md`, `tests/fixtures/bad_ai_json_test.json`, `tests/fixtures/bad_ai_json_syntax_test.json`.

- Ticket 9 checked these changes against `docs/tickets/00-index.md` (section "Small changes from the PRD and plan") and `docs/final_checklist.md`.

## Further Notes

- **Explain it (for the viewing).** Python is the strict rule-follower that is fast and consistent but only knows the keywords it was given. ChatGPT understands meaning but can make mistakes. Comparing both, and checking the AI against the source, gives a result that is better than either alone.
- Keep the script simple: short functions, clear names, comments that say why.
- Write the PRD, data and README before writing any code.
- Do not hide disagreements between Python and ChatGPT. Explaining them is part of the assessment.
