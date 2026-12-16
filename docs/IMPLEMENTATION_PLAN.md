# Implementation Plan: AI-Powered Customer Support and Issue Management System

Based on the approved PRD (`docs/PRD.md`). For a beginner on Windows with VS Code, Python 3, ChatGPT Free, Git and GitHub. Nothing here needs paid tools, APIs, cloud hosting, a database or Python packages.

> **Note:** The tickets in `tickets/` replace this plan where they differ. The main differences: the Python code is split into several files in `src/` (not one `main.py`); ChatGPT's analysis and replies are also saved as JSON (Ticket 6); Python also gives a rule-based priority (Ticket 3); `reports/critical_issues.md` is created in Ticket 7 and `reports/action_plan.md` in Ticket 8; and small `unittest` tests are added in Ticket 9. Follow the tickets, and use this plan for the overall picture. File paths in this plan follow the project's folder structure (see `docs/tickets/00-index.md`, section "Where files go"). Skip any `mkdir` for a folder you already have.

## How to use this plan

- Do the stages in order. Don't start a stage until the "Done when" list of the previous one is true.
- Use the **VS Code terminal** (Terminal > New Terminal, or Ctrl+`). It is PowerShell, and all commands below are PowerShell.
- If `python` doesn't work on your machine, use `py` instead everywhere.
- Commit to Git at the end of every stage. That gives you far more than the 5 commits the PRD needs.
- **ChatGPT Free** does the required AI analysis (Stages 7–8). Claude Free (or ChatGPT) may be used only to explain an error message or a concept. Write your own code and your own complaints, and make sure you can explain every line, because you will be asked.
- Never paste real customer data into any AI tool. All data here is fictional.
- Times are rough guesses for a beginner.

---

## Stage 0: Check your tools (30 min)

1. **Goal.** Confirm everything is installed and you have accounts.
2. **Files/folders.** None yet.
3. **Content.** None.
4. **Commands.**
   ```
   python --version
   git --version
   code --version
   ```
   - If `python` is not found (or opens the Microsoft Store), try `py --version`. If that also fails, install Python 3 from python.org and tick **Add python.exe to PATH** in the installer.
   - If `git` is not found, install Git for Windows from git-scm.com (default options are fine).
   - If `code` is not found, VS Code still works. You'll just open folders with File > Open Folder.
   - In VS Code, install the free **Python** extension by Microsoft (Extensions icon, search "Python").
   - Create a free GitHub account at github.com and a free ChatGPT account at chatgpt.com.
   - Tell Git who you are (use a name you're happy to show on GitHub):
   ```
   git config --global user.name "Your Name"
   git config --global user.email "you@example.com"
   ```
5. **Check.** The three version commands print version numbers (Python must start with 3). You can log in to GitHub and ChatGPT.
6. **Done when.** All tools work and both accounts exist.

---

## Stage 1: Project folder, Git and GitHub (45 min)

1. **Goal.** Create the project folder, put the PRD in it and push the first commit to GitHub.
2. **Files/folders.**
   - Folder: `customer-support-ai`, with `docs` inside it.
   - Files: `README.md`, `.gitignore`, `docs/PRD.md`.
3. **Content.**
   - `README.md` (draft, finished in Stage 11): project title, one paragraph on what it does, a line saying all data is fictional, and a "Tools used" line (Python standard library, VS Code, ChatGPT Free, Git, GitHub).
   - `.gitignore`: one entry per line for `__pycache__/`, `*.pyc`, `.vscode/`, `.env`, `Thumbs.db`, and the temporary run files `run1.txt` and `run2.txt`.
   - `docs/PRD.md`: the approved PRD, copied unchanged.
4. **Commands.**
   ```
   cd $HOME\Documents
   mkdir customer-support-ai
   cd customer-support-ai
   mkdir docs
   git init
   git branch -M main
   New-Item README.md -ItemType File
   New-Item .gitignore -ItemType File
   copy "$HOME\Downloads\PRD.md" docs\PRD.md
   code .
   ```
   Adjust the `copy` path to wherever you saved the PRD. Edit `README.md` and `.gitignore` in VS Code and save them.

   On GitHub: click **New repository**, name it `customer-support-ai`, leave "Add a README" and ".gitignore" **unticked**, then **Create repository**. Copy the repository URL it shows, then:
   ```
   git add .
   git commit -m "Add project setup, README draft and PRD"
   git remote add origin https://github.com/YOUR-USERNAME/customer-support-ai.git
   git push -u origin main
   ```
   A browser window may ask you to sign in to GitHub the first time.
5. **Check.**
   ```
   git status
   git log --oneline
   ```
   `git status` says "nothing to commit, working tree clean". `git log` shows 1 commit. Refresh the GitHub page and you see the three files.
6. **Done when.** The repository is on GitHub with `README.md`, `.gitignore` and `docs/PRD.md`.

---

## Stage 2: Create the dataset (2–3 h)

1. **Goal.** Write 24 fictional complaints and a small broken file for testing. *(PRD criteria 1–6.)*
2. **Files/folders.** Folder `data`, with `data/raw/complaints.csv` and `tests/fixtures/bad_records_test.csv`.
3. **Content.**
   - `complaints.csv`: first line (header) exactly:
     ```
     customer_id,customer_name,query_category,complaint_priority,complaint_text
     ```
     Then 24 rows, IDs `C001` to `C024`.
   - **You write the complaints yourself.** The assessment requires self-created records, so don't copy them from anywhere (including AI output). A row looks like this (format example only, write your own wording):
     ```
     C001,Ayesha Raza,Payment Issue,High,I was charged twice for the same order and I need the extra payment returned today.
     ```
   - Rules for every row:
     - Fictional names only. No real phone numbers, emails, addresses or card numbers.
     - Category must be exactly one of: `Payment Issue`, `Delivery Delay`, `Product Defect`, `Customer Service`, `Account Problem`.
     - Priority must be exactly `High`, `Moderate` or `Low` (see the PRD priority rules).
     - Complaint text: 20–400 characters, one to three sentences, **no commas** (use full stops or "and"). This keeps the CSV simple.
   - Plan the mix so you hit the PRD targets:

     | Category | High | Moderate | Low | Total |
     |---|---|---|---|---|
     | Payment Issue | 2 | 2 | 1 | 5 |
     | Delivery Delay | 2 | 2 | 1 | 5 |
     | Product Defect | 2 | 2 | 1 | 5 |
     | Customer Service | 1 | 2 | 2 | 5 |
     | Account Problem | 1 | 1 | 2 | 4 |
     | **Total** | 8 | 9 | 7 | 24 |

   - Make at least **4 mixed or unclear** complaints (for example a late parcel that also mentions rude support, or a double charge that also mentions a locked account). Pick the category you think fits best. These create the Python vs ChatGPT differences you'll explain later.
   - Make at least **2 messy** complaints with extra spaces or ALL CAPS words in the complaint text, to test cleaning.
   - Make some complaints use different words for the same problem (for example "late", "delayed", "never arrived"), so the keyword rules are tested.
   - `bad_records_test.csv`: same header, then about 6 rows that each break one rule: one valid row; one with an empty `customer_name`; one with priority `Urgent`; one with category `Billing`; one that repeats an ID already used in this file; one with a complaint under 20 characters.
4. **Commands.**
   ```
   mkdir data
   New-Item data\raw\complaints.csv -ItemType File
   New-Item tests\fixtures\bad_records_test.csv -ItemType File
   ```
   Fill the files in VS Code, then:
   ```
   (Get-Content data\raw\complaints.csv).Count
   Get-Content data\raw\complaints.csv | Where-Object { ($_ -split ",").Count -ne 5 }
   git add .
   git commit -m "Add 24 fictional complaints and bad-record test file"
   git push
   ```
5. **Check.**
   - The first command prints `25` (1 header + 24 records).
   - The second command prints **nothing**. If it prints a line, that row has too many or too few commas. Fix it.
   - Count your categories and priorities against the table above.
6. **Done when.** `complaints.csv` has 24 valid-looking rows matching the table, with at least 4 mixed and 2 messy complaints, and `bad_records_test.csv` exists. Both are pushed.

---

## Stage 3: Python script, part 1: load and validate (2 h)

1. **Goal.** Read the CSV safely and reject bad rows without crashing. *(Criteria 7, 14, 15.)*
2. **Files/folders.** Folder `src`, file `src/main.py`.
3. **Content of `src/main.py`** (build it in this order):
   - **Top of file:** a comment saying what the script does, then named constants (names in capitals):
     - the allowed categories list and allowed priorities list (copy exactly from the PRD),
     - a dictionary for priority scores: High = 3, Moderate = 2, Low = 1,
     - the default data file path. Build it from the script's own location using `pathlib` (so it works from any folder), pointing to `data/raw/complaints.csv`.
   - **Functions (one job each):**
     - `load_csv(path)`: opens the file with UTF-8 encoding, reads rows with `csv.DictReader` into a list of dictionaries. Uses `try/except FileNotFoundError` and prints a clear message (such as "Could not find file: ...") instead of crashing. Returns an empty list if the file is missing.
     - `validate_record(row, seen_ids)`: strips spaces, then checks all five fields are present and not empty, ID format (`C` followed by 3 digits), name length 2–50, category and priority in the allowed lists, text length 20–400, ID not already in `seen_ids`. Returns whether it's valid and, if not, a reason. Uses `try/except KeyError` for a missing column and `try/except ValueError` where text is converted to a number (for example the ID digits).
     - `load_and_validate(path)`: calls the two functions above in a `for` loop and returns two lists: valid records and skipped rows with reasons.
     - `main()`: if you typed a file path after the script name (`sys.argv`), use it instead of the default. Load, validate, print "Loaded X valid records. Skipped Y." and print each skipped row with its reason.
   - **Last lines:** the standard `if __name__ == "__main__":` block that calls `main()`.
4. **Commands.**
   ```
   mkdir src
   New-Item src\main.py -ItemType File
   python src\main.py
   python src\main.py tests\fixtures\bad_records_test.csv
   python src\main.py data\no_such_file.csv
   git add .
   git commit -m "Add CSV loading and validation with error handling"
   git push
   ```
5. **Check.**
   - Run 1 prints "Loaded 24 valid records. Skipped 0."
   - Run 2 lists every bad row with a reason, and no red error text (traceback).
   - Run 3 prints your friendly "file not found" message and no traceback.
6. **Done when.** All three runs behave as above. If run 1 skips good rows, fix the data or the rules before moving on.

---

## Stage 4: Python script, part 2: clean, convert, organise, display (2 h)

1. **Goal.** Prepare each record for analysis and show the records in a readable table. *(Criteria 8–11.)*
2. **Files/folders.** Edit `src/main.py` only.
3. **Content to add:**
   - `clean_text(text)`: returns a copy that is lowercase, trimmed, has single spaces and has punctuation removed (use `re` or `str` methods). The original text is never changed.
   - `add_fields(record)`: adds `clean_text` (string), `priority_score` (integer, looked up from the priority dictionary), `word_count` (integer, count of words). This is where your explicit type conversions live. Keep a short comment on each conversion.
   - `sort_records(records)`: returns records sorted by `priority_score` highest first, then by Customer ID.
   - `group_by_category(records)`: returns a dictionary where each category name holds a list of its records (use the assigned `query_category` for now).
   - `display_records(records)`: prints one line per record with ID, name, category, priority and the first ~50 characters of the complaint (add "..." if cut). Use f-strings with fixed widths so the columns line up.
   - Update `main()` to call these after validation.
4. **Commands.**
   ```
   python src\main.py
   git add .
   git commit -m "Add cleaning, type conversion, sorting and record display"
   git push
   ```
5. **Check.**
   - The table lists all 24 records with High priority first.
   - Your messy complaints show clean spacing in the matching copy (temporarily print one `clean_text` value to see it, then remove that line).
   - Temporarily print `type(...)` of `priority_score` and `word_count` and confirm they are `int`. Remove those lines afterwards.
6. **Done when.** The script prints a tidy sorted table without errors and you can say in one sentence what each new function does.

---

## Stage 5: Python script, part 3: classify, count, summarise, save (3 h)

1. **Goal.** Classify each complaint by keywords, count results and write the output files. *(Criteria 12, 13, 16, 17.)*
2. **Files/folders.** Edit `src/main.py`. The script creates the `outputs` folder itself, with `data/processed/python_results.csv` and `data/processed/python_summary.txt`.
3. **Content to add:**
   - **Keyword lists** (a dictionary near the top: category name to list of words or phrases). Starter lists, which you will tune in Stage 6:
     - Payment Issue: charged, charge, payment, refund, billing, invoice, card, deducted, overcharged, transaction
     - Delivery Delay: delivery, delivered, late, delay, shipping, parcel, courier, tracking, arrived, package
     - Product Defect: broken, defective, damaged, faulty, cracked, not working, stopped working, wrong item, quality, scratched
     - Customer Service: support, agent, rude, unhelpful, ignored, no reply, representative, hung up, staff
     - Account Problem: login, log in, password, locked, username, reset, sign in, verification, account
   - `classify_complaint(clean_text)`: for each category counts how many of its keywords appear in the text, picks the highest count, and returns `Needs Review` on a tie or when all counts are zero.
   - `is_urgent(record)`: true if priority is High or the text contains words like "urgent", "immediately", "charged twice", "fraud", "still waiting".
   - `count_by(records, field)`: returns a dictionary of counts. Use it for category, priority and (extra) category-priority pairs.
   - `build_summary(...)`: returns text with total loaded, skipped, counts per category and priority, most common category, urgent complaints, and the average words per complaint (a `float`, rounded to 1 decimal).
   - `save_results(...)`: writes `data/processed/python_results.csv` (columns: customer_id, customer_name, query_category, complaint_priority, python_category, urgent, word_count) with the `csv` module, and writes the summary text to `data/processed/python_summary.txt`. It also prints the summary.
   - Use `if/elif/else`, `for` loops, and arithmetic, comparison, logical (`and`, `or`, `not`) and membership (`in`) operators naturally inside these functions. By now you should have at least six functions.
4. **Commands.**
   ```
   python src\main.py
   Get-Content data\processed\python_summary.txt
   git add .
   git commit -m "Add keyword classification, counts and summary output"
   git push
   ```
5. **Check.**
   - `python_summary.txt` exists and matches what was printed.
   - Category counts add up to the number of valid records (24). Priority counts add up to 24.
   - Open `python_results.csv` and read 5 rows: does each `python_category` make sense for the complaint?
6. **Done when.** Counts add up and the two output files exist.

---

## Stage 6: Verify and tune the Python part (1.5 h)

1. **Goal.** Prove the Python part meets the PRD, then lock it before the AI work. *(Criteria 7–18.)*
2. **Files/folders.** Optional new file `docs/test_log.md`. Edit keyword lists in `src/main.py` if needed.
3. **Content.** `docs/test_log.md` is a small table: test, what you did, expected result, actual result, pass/fail. Use the tests from the PRD Testing Decisions:
   - hand-count of categories and priorities vs printed counts,
   - bad records file,
   - missing file,
   - 5 spot-checked classifications,
   - same output on two runs.

   If many records come out as Needs Review or wrong, add or remove keywords, then re-run. Some wrong answers are fine and useful: they are what you'll explain in Stage 10. Don't tune the keywords to match your labels perfectly.
4. **Commands.**
   ```
   python src\main.py > run1.txt
   python src\main.py > run2.txt
   Compare-Object (Get-Content run1.txt) (Get-Content run2.txt)
   Remove-Item run1.txt, run2.txt
   git add .
   git commit -m "Verify Python part and add test log"
   git push
   ```
5. **Check.** `Compare-Object` prints nothing, which means both runs were identical. Your test log has all rows marked pass.
6. **Done when.** Criteria 7–18 are true. **From here, don't change the Python classification keywords**, so the comparison stays fair.

---

## Stage 7: ChatGPT analysis (2–3 h)

1. **Goal.** Get ChatGPT's independent classification and analysis, and save everything unedited. *(Criteria 19–21, 23.)*
2. **Files/folders.** Folder `ai`, with:
   - `ai/prompts/prompts.md`
   - `ai/prompts/batch1_input.txt`, `ai/prompts/batch2_input.txt`, `ai/prompts/batch3_input.txt`
   - `ai/outputs/batch1_raw.txt`, `ai/outputs/batch2_raw.txt`, `ai/outputs/batch3_raw.txt`
   - `ai/outputs/analysis_raw.txt`
   - `ai/outputs/replies_raw.txt`
3. **Content.**
   - Input files: one line per complaint in the form `C001: complaint text`. **Only the ID and the text.** No category, no priority, no name, and nothing from Python's results.
   - `prompts.md`: every prompt you used, word for word, with the date.
   - `*_raw.txt`: ChatGPT's replies pasted exactly as given. Don't edit them.
   - **Prompt A (classification), a new chat for each batch.** Suggested wording:
     > You are helping analyse customer complaints for a small online shop. Each line below starts with a Customer ID. Use only the text given. Do not invent details. For each complaint give: ai_category (exactly one of: Payment Issue, Delivery Delay, Product Defect, Customer Service, Account Problem), ai_urgency (exactly High, Moderate or Low) and ai_reason (one short line, no commas). Return only CSV text in a code block. The first line must be: customer_id,ai_category,ai_urgency,ai_reason. Then one line per complaint and nothing else.
     > [paste the batch]
   - **Prompt B (tasks 3–6), a new chat with all 24 complaints.**
     > Below are 24 customer complaints. Use only this text and do not invent facts. Give me: (1) recurring concerns, each backed by at least two Customer IDs; (2) what customers expect (refund, replacement, apology, fix), with IDs; (3) areas where the business should improve; (4) 5 to 8 practical recommendations. Keep it short and list Customer IDs as evidence.
     > [paste all 24]

     If the free plan cuts you off, do it in batches and write down that you did.
   - **Prompt C (task 7), per batch of 8.**
     > For each complaint below write a short polite reply of 2 to 3 sentences. Do not promise refund amounts, dates or anything not stated in the complaint. Start each reply with its Customer ID.
     > [paste the batch]
4. **Commands.**
   ```
   mkdir ai
   Import-Csv data\raw\complaints.csv | Select-Object -First 8 | ForEach-Object { "$($_.customer_id): $($_.complaint_text)" } | Set-Content ai\prompts\batch1_input.txt
   Import-Csv data\raw\complaints.csv | Select-Object -Skip 8 -First 8 | ForEach-Object { "$($_.customer_id): $($_.complaint_text)" } | Set-Content ai\prompts\batch2_input.txt
   Import-Csv data\raw\complaints.csv | Select-Object -Skip 16 | ForEach-Object { "$($_.customer_id): $($_.complaint_text)" } | Set-Content ai\prompts\batch3_input.txt
   (Get-Content ai\prompts\batch1_input.txt).Count
   New-Item ai\prompts\prompts.md, ai\outputs\batch1_raw.txt, ai\outputs\batch2_raw.txt, ai\outputs\batch3_raw.txt, ai\outputs\analysis_raw.txt, ai\outputs\replies_raw.txt -ItemType File
   ```
   Open each input file, copy it into ChatGPT with the prompt, and paste the reply into the matching raw file. Then:
   ```
   git add .
   git commit -m "Save ChatGPT prompts and raw responses"
   git push
   ```
5. **Check.** Each input file has 8 lines. Each classification reply has a header plus 8 rows with the right IDs. You have a reply for all 7 AI tasks: classification, urgency (both from Prompt A), recurring concerns, expectations, improvement areas, recommendations (Prompt B), and replies (Prompt C).
6. **Done when.** All raw replies and prompts are saved, unedited, and committed.

---

## Stage 8: Check the AI output and build the results CSV (2–3 h)

1. **Goal.** Verify ChatGPT against the source complaints, then save its category and urgency answers as a CSV for Python. *(Criteria 22, 24, 25.)*
2. **Files/folders.** `ai/outputs/validation_log.md` and `ai/outputs/chatgpt_results.csv`.
3. **Content.**
   - `validation_log.md`, in three parts:
     1. **Classification table:** one row per complaint with Customer ID, ChatGPT category, ChatGPT urgency, verdict (**Verified**, **Corrected** or **Rejected**) and a note. Re-read the original complaint for each row. If ChatGPT looks wrong, write what you think is right in the note.
     2. **Analysis checks** for Prompts B and C: for each recurring concern, confirm at least two of the listed IDs really mention it; confirm any quoted phrase exists; confirm counts (where ChatGPT gives them) against Python's counts (Python wins); confirm replies don't promise things not in the complaint. Give each item a verdict.
     3. **Format fixes:** a list of every change you made when copying into the CSV.
   - `chatgpt_results.csv`: the header `customer_id,ai_category,ai_urgency,ai_reason` once, then 24 rows copied from the three code blocks. **Keep ChatGPT's answers as given, even when they are wrong.** Only fix format (a misspelled category name, extra spaces, a stray comma in the reason), and log each fix. A wrong answer gets "Corrected" in the log, not a silent change in the CSV. That way the comparison shows what the AI really did.
4. **Commands.**
   ```
   New-Item ai\outputs\validation_log.md, ai\outputs\chatgpt_results.csv -ItemType File
   (Get-Content ai\outputs\chatgpt_results.csv).Count
   Get-Content ai\outputs\chatgpt_results.csv | Where-Object { ($_ -split ",").Count -ne 4 }
   Import-Csv ai\outputs\chatgpt_results.csv | Group-Object customer_id | Where-Object Count -gt 1
   git add .
   git commit -m "Add validation log and ChatGPT results CSV"
   git push
   ```
5. **Check.** The first command prints `25`. The second and third commands print nothing (no bad lines, no duplicate IDs). Every complaint has a verdict in the log.
6. **Done when.** The log covers every AI output, and `chatgpt_results.csv` has 24 clean rows.

---

## Stage 9: Python comparison step (3 h)

1. **Goal.** Python loads the ChatGPT CSV, matches it to the complaints and builds the comparison. *(Criteria 26–29.)*
2. **Files/folders.** Edit `src/main.py`. Create `tests/fixtures/bad_ai_results_test.csv`. The script writes `data/processed/comparison.csv`.
3. **Content to add to `main.py`:**
   - `load_ai_results(path)`: reads `ai/outputs/chatgpt_results.csv` like the complaints file (with `FileNotFoundError` handling).
   - `validate_ai_row(row, valid_ids, seen_ids)`: trims spaces, compares category and urgency without caring about capitals, and rejects unknown IDs, duplicate IDs, invalid categories and invalid urgency, each with a reason.
   - `match_results(records, ai_rows)`: builds a dictionary keyed by Customer ID and looks up each complaint. A complaint with no AI row is reported as "Missing AI result".
   - `build_comparison_rows(...)`: one row per complaint with the PRD columns: customer_id, assigned category, Python category, ChatGPT category, Python matches assigned, ChatGPT matches assigned, Python matches ChatGPT, assigned priority, ChatGPT urgency, urgency matches (yes/no).
   - `agreement(rows, column)`: returns a percentage as a `float`.
   - `save_comparison(rows)`: writes `data/processed/comparison.csv`. Print the number of mismatches and the three agreement percentages.
   - `main()` accepts an optional second path (after the complaints path) for the AI results file.
   - **Test file:** copy your real results file, then break the copy:
     ```
     copy ai\outputs\chatgpt_results.csv tests\fixtures\bad_ai_results_test.csv
     ```
     Open the copy and: delete the row for `C024`, change one category to `Billing`, change one urgency to `Critical`, add a duplicate of one existing row, and add a row with ID `C999`.
4. **Commands.**
   ```
   python src\main.py data\raw\complaints.csv ai\outputs\chatgpt_results.csv
   python src\main.py data\raw\complaints.csv tests\fixtures\bad_ai_results_test.csv
   python src\main.py tests\fixtures\bad_records_test.csv
   git add .
   git commit -m "Add Python vs ChatGPT comparison step"
   git push
   ```
5. **Check.**
   - Run 1 prints agreement percentages and creates `data/processed/comparison.csv` with 24 rows.
   - Hand-count one pair (for example Python vs assigned "yes" rows divided by 24) and confirm it matches the printed percentage.
   - Run 2 reports the unknown ID, duplicate, invalid category, invalid urgency and the missing `C024`, with no traceback.
   - Run 3 (the earlier bad-record test) still works.
6. **Done when.** Comparison output is correct, and all bad-data tests are reported without crashing.

---

## Stage 10: Explain differences, critical issues, action plan and report (3–4 h)

1. **Goal.** Turn the results into the management deliverables. *(Criteria 30–33.)*
2. **Files/folders.** Folder `reports`, with `reports/comparison_notes.md`, `reports/action_plan.md` and `reports/management_report.md`.
3. **Content.**
   - `comparison_notes.md`: the three agreement percentages, then one row per mismatch (Customer ID, assigned, Python, ChatGPT, short reason). Pick each reason from the PRD list (more than one issue in the complaint, missing keyword, slang or sarcasm, ChatGPT used context, ChatGPT made a mistake, arguable original label). Finish with 3–4 plain sentences on the overall pattern.
   - `action_plan.md`, in two parts:
     1. **Choosing the three critical issues.** A table of 5–8 candidate issues taken from Python's counts and ChatGPT's recurring concerns. Columns: issue, number of High-priority complaints, number of repeats, customer damage (1–3), evidence (Customer IDs). Rank them by the PRD rule: High-priority count first, then repeats, then damage. The top three are your critical issues.
     2. **Action plan table.** For each of the three issues: action, owner (a role, such as Payments Team), timeframe (immediate, 30 days or 90 days) and success measure.
   - `management_report.md` (1–2 pages, plain English, no code): purpose; data used (24 fictional complaints); key numbers; Python vs ChatGPT findings; the three critical issues with evidence IDs; the action plan; limits of the analysis (small data, simple keywords, AI can be wrong, you wrote the labels); next steps.
4. **Commands.**
   ```
   mkdir reports
   New-Item reports\comparison_notes.md, reports\action_plan.md, reports\management_report.md -ItemType File
   (Get-Content reports\management_report.md | Measure-Object -Word).Words
   git add .
   git commit -m "Add comparison notes, action plan and management report"
   git push
   ```
5. **Check.**
   - The word count is roughly 400–800 (about 1–2 pages).
   - Every mismatch in `comparison.csv` has a reason in your notes.
   - Every number in the report matches `python_summary.txt` or `comparison.csv`.
   - Every critical issue lists real Customer IDs, and you opened those complaints to confirm they say what you claim.
6. **Done when.** The three report files are complete and every claim in them can be traced to a file in the repository.

---

## Stage 11: README, final audit and rehearsal (2 h)

1. **Goal.** Finish the README, check every PRD criterion and push the final version. *(Criteria 34–40.)*
2. **Files/folders.** Edit `README.md`. No new files.
3. **Content of `README.md`:**
   - what the project does (3–4 sentences),
   - tools used: Python standard library, VS Code, ChatGPT Free, Git, GitHub (no paid API, no packages),
   - a clear note that **all data is fictional and AI output is a draft that must be checked by a person**,
   - the folder structure,
   - how to run: the commands from Stage 9,
   - what each output file contains,
   - the workflow in 6–8 short steps (Python, ChatGPT, validate, copy to CSV, compare, report),
   - known limits.
4. **Commands.**
   ```
   python src\main.py data\raw\complaints.csv ai\outputs\chatgpt_results.csv
   git grep -n -i -E "api_key|secret|token|@"
   git status
   git log --oneline
   git add .
   git commit -m "Finish README and final checks"
   git push
   ```
5. **Check.**
   - Go through the 40 acceptance criteria in `docs/PRD.md` one by one and tick each. Fix anything that's missing.
   - `git grep` should show no keys or real emails. Review every hit. (The word "token" or "@" inside a complaint is fine if fictional.)
   - `git log --oneline` shows at least 5 meaningful commits.
   - The GitHub page shows your latest files. If your assessor needs access, make the repository public (safe, since the data is fictional) or add them as a collaborator.
   - Practise a 2-minute explanation out loud:
     1. what problem this solves,
     2. how Python classifies,
     3. what you asked ChatGPT and how you checked it,
     4. why Python and ChatGPT sometimes disagree,
     5. why you kept ChatGPT's wrong answers unchanged in the CSV,
     6. your three critical issues.
6. **Done when.** Every criterion is ticked, the final commit is on GitHub and you can explain each stage without reading.

---

## Commit plan (summary)

| Stage | Commit message |
|---|---|
| 1 | Add project setup, README draft and PRD |
| 2 | Add 24 fictional complaints and bad-record test file |
| 3 | Add CSV loading and validation with error handling |
| 4 | Add cleaning, type conversion, sorting and record display |
| 5 | Add keyword classification, counts and summary output |
| 6 | Verify Python part and add test log |
| 7 | Save ChatGPT prompts and raw responses |
| 8 | Add validation log and ChatGPT results CSV |
| 9 | Add Python vs ChatGPT comparison step |
| 10 | Add comparison notes, action plan and management report |
| 11 | Finish README and final checks |

## If you get stuck

- Read the **last line** of any red error message first. It usually names the problem and the line number.
- Paste only the error and the few lines of your code around it into ChatGPT or Claude Free and ask for an explanation, not a rewritten script.
- If Git complains, run `git status` and read what it says before trying anything else.
