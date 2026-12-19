# Final Checklist

All 40 acceptance criteria from `docs/PRD.md`. A ticked box means I checked it. Boxes left open need a check on your PC (Git, GitHub or you).

## Data

- [x] 1. At least 20 records, self-written. `data/raw/complaints.csv` has 24. (Only you can confirm you wrote them.)
- [x] 2. All five fields filled in. Checked by the loader: 0 skipped.
- [x] 3. All four required categories plus Account Problem. 5, 5, 5, 5, 4.
- [x] 4. Priorities are only High, Moderate, Low: 8, 9, 7.
- [x] 5. IDs C001-C024, all unique.
- [x] 6. Mixed complaints (C005, C007, C011, C012, C017) and messy complaints (C004, C014, C021), listed in `docs/data_notes.md`.

## Python

- [x] 7. Loads the CSV into a list of dictionaries. `src/loader.py`, `load_csv`.
- [x] 8. Sorted by priority score, grouped by category. `sort_records`, `group_by_category`.
- [x] 9. Displays all records. `display_records`, `display_classified` in `src/main.py`.
- [x] 10. Uses str, int, float, list, dict and three or more conversions: `int(PRIORITY_SCORES[...])`, `int(len(...))`, `int(digits)`, `float(sum(...))`.
- [x] 11. Cleans strings. `clean_text`.
- [x] 12. Classifies into five categories or Needs Review. `src/classifier.py`.
- [x] 13. `if/elif/else`, `for`, more than six functions, all operator types.
- [x] 14. `try/except` for `FileNotFoundError`, `KeyError`, `ValueError`. Missing file prints a message.
- [x] 15. `bad_records_test.csv` skips 5 rows with reasons (C101 first row is valid).
- [x] 16. Counts per category and priority add up to 24.
- [x] 17. Summary printed and saved. `data/processed/python_summary.txt`.
- [x] 18. Full run finishes with no uncaught errors. Re-check in the VS Code terminal.

## ChatGPT

- [ ] 19. New chats, no labels shown. Check `ai/prompts/prompts.md` and `batch*_input.txt` (ID and text only). Fill in the empty date and chat tables there.
- [x] 20. All seven AI tasks covered: classification and urgency (Prompt A), analysis (Prompt B), replies and expectations (Prompt C).
- [x] 21. Prompts and responses saved in `ai/prompts` and `ai/outputs`.
- [x] 22. `ai/outputs/validation_log.md` has a verdict for every output.

## ChatGPT results file

- [x] 23. Prompt A asked for exactly the four columns. Raw replies in `batch1_raw.txt` to `batch3_raw.txt`.
- [x] 24. `chatgpt_results.csv` has the header and 24 rows.
- [x] 25. Values equal the raw replies (checked 24 of 24). Format fixes: none (log, Part 3).
- [x] 26. Python loads it and matches by Customer ID. `src/comparison.py`.
- [x] 27. `bad_ai_results_test.csv` reports Billing, Critical, duplicate C001 and unknown C999, and lists C002, C004, C024 as missing. No crash.

## Integration

- [x] 28. `data/processed/comparison.csv` has 24 rows.
- [x] 29. Agreement printed: 75.0%, 95.8%, 70.8%, 83.3%. Hand count of Python vs ChatGPT: 17 of 24 = 70.8%.
- [x] 30. Every mismatch has a reason in `reports/comparison_notes.md` (7 category, 4 urgency).
- [x] 31. Exactly three critical issues with Customer IDs. `reports/critical_issues.md`.
- [x] 32. Action plan with action, owner, timeframe, success measure. `reports/action_plan.md`.
- [x] 33. Management report, 564 words, plain English, all sections. `reports/management_report.md`.

## Project

- [x] 34. Only free tools. `requirements.txt` has comments only.
- [x] 35. README lists the tools and how to run.
- [ ] 36. On GitHub with at least 5 commits. Run `git log --oneline`.
- [x] 37. README says the data is fictional and AI output must be checked by a person.
- [ ] 38. No real personal data or secrets. Run `git grep -n -i -E "api_key|secret|token|@"` and review each hit.
- [x] 39. PRD has no application code.
- [ ] 40. You can explain each step. Rehearse the 2-minute talk.
