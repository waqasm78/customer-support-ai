# Ticket 8: Generate management report and workflow documentation

Status: To do
Estimate: 3–4 hours
Dependencies: Ticket 7.
PRD links: Comparison and Critical Issues (action plan, management report), Workflow, Acceptance Criteria 32, 33.

## Purpose

Turn the results into what a manager reads: an action plan and a short management report in plain English. Also write the workflow document that shows how the whole project fits together, so you can explain it and anyone can re-run it.

## Files

| Action | File | Job |
|---|---|---|
| Create | `reports/action_plan.md` | Action, owner, timeframe and success measure for each issue |
| Create | `reports/management_report.md` | The 1–2 page report |
| Create | `docs/workflow.md` | Step-by-step workflow, data flow and how to re-run |

## Steps

1. Create the files:
   ```
   New-Item reports\action_plan.md, reports\management_report.md, docs\workflow.md -ItemType File
   ```
2. **`action_plan.md`:** a table with one row for each of the three critical issues from `critical_issues.md`. Columns: issue, evidence (Customer IDs), action, owner (a role such as Payments Team, not a person), timeframe (immediate, 30 days or 90 days) and success measure (something you could count, such as "double-charge complaints drop to zero in 30 days"). Use ChatGPT's recommendations only where your validation log marks them Verified or Corrected.
3. **`management_report.md`:** 1–2 pages in plain English, no code, with these headings:
   - Purpose
   - Data used (24 fictional complaints, how they were made)
   - Key numbers (totals, category and priority counts, urgent complaints, from `python_summary.txt`)
   - Python vs ChatGPT findings (agreement percentages and the main reasons for differences, from `comparison.csv` and `comparison_notes.md`)
   - Three critical issues (with evidence IDs)
   - Action plan (a short version of the table)
   - Limits of the analysis (small fictional dataset, simple keyword rules, AI can be wrong, you wrote the labels, results can vary between ChatGPT runs)
   - Next steps
   Write short sentences. Explain any term a manager wouldn't know, such as `Needs Review`.
4. **`workflow.md`:** write:
   - the 12 workflow steps from the PRD in your own words, each with the file it produces,
   - a "data flow" section: `complaints.csv` goes into Python and gives `python_results.csv`, `python_summary.txt`; the batch input files go into ChatGPT and give `chatgpt_results.csv` and `ai_analysis.json`; Python combines them into `comparison.csv`; you write the notes, issues, action plan and report,
   - a short list of the manual steps (copying to ChatGPT, saving replies, building the CSV and JSON) and the automatic steps (everything `python src\main.py` does),
   - a "how to re-run" section with the exact commands from the tickets,
   - optionally a simple flowchart. GitHub shows text diagrams written in a code block marked `mermaid`: one box per step, arrows between them.
5. Check every number and ID (tests below), then commit:
   ```
   git add .
   git commit -m "Add action plan, management report and workflow documentation"
   git push
   ```

## Acceptance criteria

- [ ] The action plan has exactly three issues, each with evidence IDs, action, owner role, timeframe and success measure.
- [ ] The report is about 400–800 words (1–2 pages) and has every heading above.
- [ ] Every number in the report matches `python_summary.txt` or `comparison.csv`.
- [ ] Every Customer ID cited exists in `complaints.csv` and supports the claim.
- [ ] The report states the limits of the analysis and says the data is fictional and AI output was checked by a person.
- [ ] The report contains no code, and the language is plain English.
- [ ] `workflow.md` covers all 12 PRD workflow steps, the data flow and the re-run commands, and the commands work as written.

## Tests

| Check | Command | Expected |
|---|---|---|
| Word count | `(Get-Content reports\management_report.md \| Measure-Object -Word).Words` | About 400–800 |
| Headings present | Look for the eight headings | All present |
| IDs are real | `$ids = (Import-Csv data\raw\complaints.csv).customer_id; Select-String -Path reports\management_report.md, reports\action_plan.md -Pattern 'C\d{3}' -AllMatches \| ForEach-Object { $_.Matches.Value } \| Sort-Object -Unique \| Where-Object { $_ -notin $ids }` | Nothing printed |
| Numbers traceable | List each number in the report next to the file it came from (in a scratch note) | Every number has a source |
| Plain English | Read the report aloud, or give it to someone who hasn't seen the project | They can say what the three issues are |
| Action plan complete | Check the table | 3 rows, no empty cell |
| Workflow works | Follow `workflow.md` re-run commands exactly | `data\processed\` files are created again with no errors |
