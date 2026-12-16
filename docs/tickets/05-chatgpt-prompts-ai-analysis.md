# Ticket 5: Prepare ChatGPT prompts and save AI analysis

Status: To do
Estimate: 3–4 hours
Dependencies: Ticket 1 (data) and Ticket 4 (Python rules frozen, so the AI result can't influence them).
PRD links: AI Tasks 1–6, "How ChatGPT output enters Python", Validation, Acceptance Criteria 19, 21, 22 (classification and analysis), 23–25.

## Purpose

Get ChatGPT's independent classification and urgency for every complaint, plus its analysis of recurring concerns, customer expectations, improvement areas and recommendations. Save everything unedited, check it against the source complaints, and turn the classification into `ai/outputs/chatgpt_results.csv` for Python. Suggested replies and JSON come in Ticket 6.

## Files

| Action | File | Job |
|---|---|---|
| Create | `ai/prompts/prompts.md` | Every prompt used, word for word, with the date |
| Create | `ai/prompts/batch1_input.txt`, `batch2_input.txt`, `batch3_input.txt` | Complaints sent to ChatGPT (ID and text only) |
| Create | `ai/outputs/batch1_raw.txt`, `batch2_raw.txt`, `batch3_raw.txt` | ChatGPT's classification replies, unedited |
| Create | `ai/outputs/analysis_raw.txt` | ChatGPT's analysis reply, unedited |
| Create | `ai/outputs/validation_log.md` | Your checks against the source complaints |
| Create | `ai/outputs/chatgpt_results.csv` | ChatGPT's category and urgency as CSV |

## Steps

1. Create the input files. They contain **only** the ID and the complaint text: no category, no priority, no name and nothing from Python.
   ```
   Import-Csv data\raw\complaints.csv | Select-Object -First 8 | ForEach-Object { "$($_.customer_id): $($_.complaint_text)" } | Set-Content ai\prompts\batch1_input.txt
   Import-Csv data\raw\complaints.csv | Select-Object -Skip 8 -First 8 | ForEach-Object { "$($_.customer_id): $($_.complaint_text)" } | Set-Content ai\prompts\batch2_input.txt
   Import-Csv data\raw\complaints.csv | Select-Object -Skip 16 | ForEach-Object { "$($_.customer_id): $($_.complaint_text)" } | Set-Content ai\prompts\batch3_input.txt
   New-Item ai\prompts\prompts.md, ai\outputs\batch1_raw.txt, ai\outputs\batch2_raw.txt, ai\outputs\batch3_raw.txt, ai\outputs\analysis_raw.txt, ai\outputs\validation_log.md, ai\outputs\chatgpt_results.csv -ItemType File
   ```
2. Save these two prompts in `prompts.md` with today's date.

   **Prompt A (classification).** Use a **new chat for each batch**.
   > You are helping analyse customer complaints for a small online shop. Each line below starts with a Customer ID. Use only the text given. Do not invent details. For each complaint give: ai_category (exactly one of: Payment Issue, Delivery Delay, Product Defect, Customer Service, Account Problem), ai_urgency (exactly High, Moderate or Low) and ai_reason (one short line, no commas). Return only CSV text in a code block. The first line must be: customer_id,ai_category,ai_urgency,ai_reason. Then one line per complaint and nothing else.
   > [paste the batch]

   **Prompt B (analysis).** A new chat with all 24 complaints (`Get-Content` the three input files together). If the free plan cuts you off, split it, and write down that you did.
   > Below are 24 customer complaints. Use only this text and do not invent facts. Give me: (1) recurring concerns, each backed by at least two Customer IDs; (2) what customers expect (refund, replacement, apology, fix), with IDs; (3) areas where the business should improve; (4) 5 to 8 practical recommendations. Keep it short and list Customer IDs as evidence.
   > [paste all 24]
3. Paste each ChatGPT reply, **exactly as given**, into the matching raw file. Commit now, before you check or fix anything. The history then proves the raw files weren't edited:
   ```
   git add .
   git commit -m "Save ChatGPT prompts, inputs and raw responses"
   git push
   ```
4. Fill in `validation_log.md` in three parts:
   1. **Classification table:** one row per complaint with Customer ID, ChatGPT category, ChatGPT urgency, verdict (**Verified**, **Corrected** or **Rejected**) and a note. Re-read the original complaint for each row. If ChatGPT looks wrong, write what you think is right in the note.
   2. **Analysis checks:** one row per recurring concern, expectation, improvement area and recommendation. Check that at least two of the listed IDs really say that, that any quoted phrase exists, and that any counts match Python's counts (Python wins). Give each a verdict.
   3. **Format fixes:** every change you made when copying into the CSV.
5. Build `chatgpt_results.csv`: the header `customer_id,ai_category,ai_urgency,ai_reason` once, then the 24 rows from the three replies. **Keep ChatGPT's answers as given, even when wrong.** Only fix format (a misspelled category name, extra spaces, a stray comma), and log each fix. Wrong answers get "Corrected" in the log, not a silent change in the CSV.
6. Run the tests below, then commit:
   ```
   git add .
   git commit -m "Add AI validation log and ChatGPT results CSV"
   git push
   ```

## Acceptance criteria

- [ ] ChatGPT classified all 24 complaints in new chats, without seeing your category, priority, name or Python's results.
- [ ] Both prompts and all raw replies are saved unedited, and the raw files were committed before the log and CSV.
- [ ] `chatgpt_results.csv` has the exact header, 24 rows, unique IDs, and only allowed categories and urgency values.
- [ ] Its values match the raw replies apart from logged format fixes.
- [ ] The validation log has a verdict for every complaint row and every analysis item.
- [ ] No real personal data was sent to ChatGPT.

## Tests

| Check | Command | Expected |
|---|---|---|
| Input lines | `(Get-Content ai\prompts\batch1_input.txt).Count` (and batches 2 and 3) | `8`, `8`, `8` |
| Inputs contain only ID and text | `Get-Content ai\prompts\batch*_input.txt \| Where-Object { $_ -notmatch '^C\d{3}: ' }` | Nothing printed |
| No labels leaked | Open an input file and look | No category, priority or name |
| Results line count | `(Get-Content ai\outputs\chatgpt_results.csv).Count` | `25` |
| Four columns | `Get-Content ai\outputs\chatgpt_results.csv \| Where-Object { ($_ -split ",").Count -ne 4 }` | Nothing printed |
| No duplicate IDs | `Import-Csv ai\outputs\chatgpt_results.csv \| Group-Object customer_id \| Where-Object Count -gt 1` | Nothing printed |
| Allowed values | `Import-Csv ai\outputs\chatgpt_results.csv \| Where-Object { $_.ai_category -notin @('Payment Issue','Delivery Delay','Product Defect','Customer Service','Account Problem') -or $_.ai_urgency -notin @('High','Moderate','Low') }` | Nothing printed |
| Every ID present | `Compare-Object (Import-Csv data\raw\complaints.csv).customer_id (Import-Csv ai\outputs\chatgpt_results.csv).customer_id` | Nothing printed |
| Log complete | Count rows in the log's classification table | 24 rows, each with a verdict |
| Raw files unedited | `git log --oneline -- ai\outputs\batch1_raw.txt` | Only the "raw responses" commit |
