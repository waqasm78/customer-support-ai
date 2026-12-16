# Ticket 1: Create and validate the synthetic dataset

Status: To do
Estimate: 2–3 hours
Dependencies: Project folder and GitHub repo exist (plan Stages 0–1).
PRD links: Data Fields, Categories, Priorities, Dataset Plan, Acceptance Criteria 1–6.

## Purpose

Write 24 fictional customer complaints that you create yourself, plus a small broken file for testing. Every later ticket depends on this data. Prove it is clean before any Python is written.

## Files

| Action | File |
|---|---|
| Create | `data/raw/complaints.csv` |
| Create | `tests/fixtures/bad_records_test.csv` |
| Create | `docs/data_notes.md` |

## Steps

1. Create the files. Your project already has `data\raw`, `tests` and `docs`, so only `tests\fixtures` is new:
   ```
   mkdir tests\fixtures
   New-Item data\raw\complaints.csv, tests\fixtures\bad_records_test.csv, docs\data_notes.md -ItemType File
   ```
2. In `complaints.csv`, make line 1 exactly:
   ```
   customer_id,customer_name,query_category,complaint_priority,complaint_text
   ```
3. Plan the mix before writing:

   | Category | High | Moderate | Low | Total |
   |---|---|---|---|---|
   | Payment Issue | 2 | 2 | 1 | 5 |
   | Delivery Delay | 2 | 2 | 1 | 5 |
   | Product Defect | 2 | 2 | 1 | 5 |
   | Customer Service | 1 | 2 | 2 | 5 |
   | Account Problem | 1 | 1 | 2 | 4 |
   | **Total** | 8 | 9 | 7 | 24 |

4. Write 24 rows, IDs `C001` to `C024`, in your own words. Don't copy from the internet, other people or AI output. Rules for every row:
   - Fictional name, 2–50 characters. No real phone numbers, emails, addresses, card numbers or order numbers.
   - Category exactly one of `Payment Issue`, `Delivery Delay`, `Product Defect`, `Customer Service`, `Account Problem`.
   - Priority exactly `High`, `Moderate` or `Low`. High = money lost, service blocked, safety concern or threat to leave. Moderate = real problem but manageable. Low = minor or a suggestion.
   - Complaint text 20–400 characters, one to three sentences, **no commas** (use full stops or "and").
   - Format example only (write your own): `C001,Ayesha Raza,Payment Issue,High,I was charged twice for the same order and need the extra payment returned today.`
5. Make at least **4 mixed or unclear** complaints (for example a late parcel that also mentions rude support). Pick the category you think fits best.
6. Make at least **2 messy** complaints with extra spaces or ALL CAPS words in the complaint text.
7. Use different words for the same problem across rows ("late", "delayed", "never arrived").
8. In `bad_records_test.csv`, copy the header and add about 6 rows that each break one rule: one valid row, one with an empty name, one with priority `Urgent`, one with category `Billing`, one that repeats an ID already used in this file, and one with a complaint under 20 characters.
9. In `data_notes.md`, write: what each field means, a statement that all data is fictional and self-written, the IDs of your mixed complaints and your messy complaints, and what each broken row in `bad_records_test.csv` is meant to test. This file is for you. Never give it to ChatGPT.
10. Run the checks below, fix any problem, then commit:
    ```
    git add .
    git commit -m "Add 24 fictional complaints and bad-record test file"
    git push
    ```

## Acceptance criteria

- [ ] `complaints.csv` has the exact header and 24 data rows, IDs `C001`–`C024`, all unique.
- [ ] Every row has all five fields filled in.
- [ ] Categories are only the five allowed values. The four required ones each appear at least 5 times, and Account Problem 4 times.
- [ ] Priorities are only High, Moderate or Low, and the counts match the table (8 / 9 / 7).
- [ ] Names are 2–50 characters. Complaint text is 20–400 characters with no commas.
- [ ] At least 4 mixed or unclear complaints and 2 messy complaints, listed in `data_notes.md`.
- [ ] All data is fictional, with no personal details, and was written by you.
- [ ] `bad_records_test.csv` has the header and about 6 rows, each breaking a different rule.

## Tests

Run each command. The "expected" column says what a pass looks like.

| Check | Command | Expected |
|---|---|---|
| Line count | `(Get-Content data\raw\complaints.csv).Count` | `25` |
| Five columns on every line | `Get-Content data\raw\complaints.csv \| Where-Object { ($_ -split ",").Count -ne 5 }` | Nothing printed |
| Unique IDs | `Import-Csv data\raw\complaints.csv \| Group-Object customer_id \| Where-Object Count -gt 1` | Nothing printed |
| Category counts | `Import-Csv data\raw\complaints.csv \| Group-Object query_category \| Select-Object Name, Count` | 5, 5, 5, 5, 4 |
| Priority counts | `Import-Csv data\raw\complaints.csv \| Group-Object complaint_priority \| Select-Object Name, Count` | 8 High, 9 Moderate, 7 Low |
| Category and priority together | `Import-Csv data\raw\complaints.csv \| Group-Object query_category, complaint_priority \| Select-Object Name, Count` | Matches your planning table |
| Invalid category | `Import-Csv data\raw\complaints.csv \| Where-Object { $_.query_category -notin @('Payment Issue','Delivery Delay','Product Defect','Customer Service','Account Problem') }` | Nothing printed |
| Invalid priority | `Import-Csv data\raw\complaints.csv \| Where-Object { $_.complaint_priority -notin @('High','Moderate','Low') }` | Nothing printed |
| Text length | `Import-Csv data\raw\complaints.csv \| Where-Object { $_.complaint_text.Length -lt 20 -or $_.complaint_text.Length -gt 400 }` | Nothing printed |
| Name length | `Import-Csv data\raw\complaints.csv \| Where-Object { $_.customer_name.Length -lt 2 -or $_.customer_name.Length -gt 50 }` | Nothing printed |
| Messy spacing exists | `Select-String -Path data\raw\complaints.csv -Pattern "  "` | At least 2 lines (or 2 rows with ALL CAPS words) |

Also read the 24 complaints once and confirm none contains a real person's details.
