# Ticket 9: Add tests, perform final review and prepare submission

Status: To do
Estimate: 4–5 hours
Dependencies: Tickets 1–8.
PRD links: Testing Decisions, Privacy and Safety, Acceptance Criteria 1–40 (final check), especially 18, 34–40.

## Purpose

Add small automated tests for the key functions, finish the README, check every PRD acceptance criterion, prove a fresh copy of the repository works, and prepare to explain the project.

## Files

| Action | File | Job |
|---|---|---|
| Create | `tests/test_loader.py` | Tests for validation and cleaning |
| Create | `tests/test_classifier.py` | Tests for category, priority and urgent rules |
| Create | `tests/test_stats.py` | Tests for counts and averages |
| Create | `tests/test_comparison.py` | Tests for AI row checks and agreement |
| Create | `tests/test_ai_json.py` | Tests for JSON checks |
| Edit | `docs/test_log.md` | Add the automated run and the manual tests from Tickets 1–8 |
| Create | `docs/final_checklist.md` | All 40 PRD criteria with evidence |
| Edit | `README.md` | Finish the README |
| Edit | `docs/PRD.md` | Add one line listing the small changes (see `docs/tickets/00-index.md`) |

## Steps

1. Create the test files:
   ```
   New-Item tests\test_loader.py, tests\test_classifier.py, tests\test_stats.py, tests\test_comparison.py, tests\test_ai_json.py -ItemType File
   ```
2. Use `unittest` from the standard library. At the top of each test file, add the `src` folder to the import path using `pathlib` and `sys.path`, so the tests can import your modules. Tests use small made-up records written inside the test, **not** the real data files, so they stay fast and predictable. Each test has a clear name that says what it checks. Write at least these (about 20 in total):
   - `test_loader.py`: a valid record passes; an empty name fails; an invalid category fails; an invalid priority fails; a duplicate ID fails; text under 20 characters fails; `clean_text` lowercases, trims, collapses spaces and removes punctuation; `clean_text` doesn't change the original string; `add_fields` gives an integer `priority_score` and `word_count`.
   - `test_classifier.py`: a clear payment sentence gives Payment Issue; a tie gives Needs Review; no keywords gives Needs Review; priority gives High, Moderate and Low for one sentence each; `is_urgent` is true for assigned High and for an urgent word.
   - `test_stats.py`: `count_by` totals equal the number of records; `most_common` handles a tie; `average` of an empty list is `0.0`; `average` of known numbers is correct.
   - `test_comparison.py`: an AI row with an unknown ID, duplicate ID, invalid category and invalid urgency is rejected; capitals and spaces are ignored; `agreement` gives `100.0` when everything matches, `0.0` when nothing does, and the right percentage for a mixed list.
   - `test_ai_json.py`: a correct small structure has no problems; a missing key, unknown ID, bad expectation, empty reply and one-ID concern are each reported; a risky phrase gives a warning.
3. Run the tests, fix failures (in your code if the code is wrong, in the test if the test is wrong), and record the result in `docs/test_log.md`.
4. Re-run every manual test from Tickets 1–8 once more on the final code. Record each as pass or fail in `docs/test_log.md`.
5. Finish `README.md` with:
   - what the project does (3–4 sentences),
   - tools used: Python standard library, VS Code, ChatGPT Free, Git, GitHub (no paid API, no API key, no packages),
   - a clear note that **all data is fictional and AI output is a draft that must be checked by a person**,
   - the folder structure,
   - how to run the program and the tests (exact commands),
   - what each output file contains,
   - the workflow in 6–8 short steps with a link to `docs/workflow.md`,
   - known limits.
6. Create `docs/final_checklist.md`: a table with all 40 PRD criteria, a tick box and the file or command that proves each. Fix anything not met. Add one line to `docs/PRD.md` listing the small changes from `docs/tickets/00-index.md`.
7. Privacy and secrets scan:
   ```
   git grep -n -i -E "api_key|secret|token|@"
   ```
   Review every hit. A fictional word inside a complaint is fine. Real emails, keys or personal data are not.
8. Prove a fresh copy works. Push first, then:
   ```
   git add .
   git commit -m "Add tests, finish README and final checklist"
   git push
   cd $env:TEMP
   git clone https://github.com/YOUR-USERNAME/customer-support-ai.git
   cd customer-support-ai
   python src\main.py
   python -m unittest discover -s tests
   ```
   Then delete the temporary copy and go back to your project folder.
9. Confirm the GitHub page shows the latest files and at least 5 meaningful commits (`git log --oneline`). If your assessor needs access, make the repository public (safe, since the data is fictional) or add them as a collaborator. Write down the repository URL for submission.
10. Optional evidence: save screenshots in `screenshots/` (a successful `python src\main.py` run, the `unittest` run showing `OK`, your ChatGPT classification chat, and the GitHub repository page). Don't include any real personal data.
11. Rehearse a 2-minute explanation out loud: the problem, how Python classifies, what you asked ChatGPT and how you checked it, why Python and ChatGPT differ, why you kept ChatGPT's wrong answers unchanged in the CSV, and your three critical issues. Practise answering "what does this function do?" for three of your own functions.

## Acceptance criteria

- [ ] At least 20 automated tests exist and all pass with `python -m unittest discover -s tests`.
- [ ] Tests use only the standard library and don't depend on the real data files.
- [ ] `docs/test_log.md` shows the automated run and every manual test marked pass.
- [ ] `docs/final_checklist.md` shows all 40 PRD criteria met, with evidence.
- [ ] A fresh `git clone` runs `python src\main.py` and the tests with no errors.
- [ ] The README covers all points in step 5, lists the free tools, and states the data is fictional and AI output must be checked by a person.
- [ ] The repository is on GitHub with at least 5 meaningful commits.
- [ ] No real personal data, API keys or secrets are in the repository.
- [ ] Only free local tools were used: Python standard library, VS Code, ChatGPT Free, Git and GitHub. No paid plan or extra packages.
- [ ] `docs/PRD.md` contains no application code and notes the small changes.
- [ ] You can explain each step in simple words.

## Tests

| Check | Command | Expected |
|---|---|---|
| Automated tests | `python -m unittest discover -s tests -v` | Every test listed, then `OK` |
| Full program | `python src\main.py` | No uncaught errors, all output files written |
| Fresh clone | Step 8 | Same results as your working copy |
| Secrets scan | `git grep -n -i -E "api_key\|secret\|token\|@"` | No real secrets or personal data |
| Commit count | `git log --oneline` | At least 5 meaningful commits |
| No packages | Look for a `requirements.txt` or `pip install` in your notes | None |
| Checklist complete | Open `docs/final_checklist.md` | 40 of 40 ticked |
| Explanation | Say the rehearsal out loud once | Under about 3 minutes and clear |
