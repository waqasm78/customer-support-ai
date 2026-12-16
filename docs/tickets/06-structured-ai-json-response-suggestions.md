# Ticket 6: Create structured AI JSON and response suggestions

Status: To do
Estimate: 3–4 hours
Dependencies: Ticket 5 (raw analysis and validation log exist).
PRD links: AI Tasks 3–7, Validation (AI), Acceptance Criteria 20, 22.

## Purpose

Get a suggested reply and a customer expectation for **every** complaint, and turn ChatGPT's analysis from Ticket 5 into structured JSON. Python then checks the JSON structure and IDs, so mistakes are caught early. You then check the content against the source complaints.

Classification and urgency stay in the CSV from Ticket 5. The JSON holds the rest. The PRD keeps tasks 3–7 as text, so this ticket adds structure on top of it and removes nothing.

## Files

| Action | File | Job |
|---|---|---|
| Edit | `ai/prompts/prompts.md` | Add Prompts C and D |
| Create | `ai/outputs/replies_raw.txt` | ChatGPT's JSON replies for suggested responses, unedited |
| Create | `ai/outputs/analysis_json_raw.txt` | ChatGPT's JSON conversion of the analysis, unedited |
| Create | `ai/outputs/ai_analysis.json` | The merged JSON file |
| Create | `src/ai_json.py` | Load and check the JSON |
| Edit | `src/config.py` | Allowed expectation values, risky phrases |
| Edit | `src/main.py` | Run the JSON check (optional 3rd path) |
| Create | `tests/fixtures/bad_ai_json_test.json` | JSON with deliberate content errors |
| Create | `tests/fixtures/bad_ai_json_syntax_test.json` | JSON with a deliberate syntax error |
| Edit | `ai/outputs/validation_log.md` | Add sections for replies and JSON content |

## The JSON format

```
{
  "complaints": [
    {"customer_id": "C001", "expectation": "refund", "suggested_response": "..."}
  ],
  "recurring_concerns": [
    {"concern": "...", "customer_ids": ["C001", "C005"]}
  ],
  "improvement_areas": ["..."],
  "recommendations": ["..."]
}
```

`expectation` must be one of `refund`, `replacement`, `apology`, `fix`, `other`.

## Steps

1. Add these prompts to `ai/prompts/prompts.md` with the date.

   **Prompt C (replies), a new chat per batch, using the same `batchN_input.txt` files as Ticket 5.**
   > For each complaint below return JSON only, in a code block: an array of objects with the keys customer_id, expectation (exactly one of: refund, replacement, apology, fix, other) and suggested_response (a polite reply of 2 to 3 sentences). Do not promise refund amounts, dates or anything not stated in the complaint. One object per complaint and nothing else.
   > [paste the batch]

   **Prompt D (convert the analysis), in the chat where you got the analysis, or a new chat with `analysis_raw.txt` pasted in.**
   > Convert the analysis below into JSON only, in a code block, with these keys: recurring_concerns (a list of objects with concern and customer_ids), improvement_areas (a list of strings) and recommendations (a list of strings). Do not add or change any content.
   > [paste analysis_raw.txt]
2. Save the replies exactly as given in `replies_raw.txt` (three code blocks) and `analysis_json_raw.txt`. Commit them straight away:
   ```
   git add .
   git commit -m "Save raw AI replies and analysis JSON"
   git push
   ```
3. Build `ai/outputs/ai_analysis.json` by hand: put all 24 complaint objects from the three batches into one `complaints` array, and add the three analysis keys. VS Code shows red squiggles for JSON mistakes (a missing comma or bracket). Right-click and choose **Format Document** to tidy it.
4. In `config.py`, add the allowed expectation list and a short list of risky phrases (for example: guarantee, within 24 hours, within 48 hours, will be refunded, full refund, compensation).
5. In `ai_json.py`, write:
   - `load_json(path)`: reads the file and uses `json.load`. Catches `FileNotFoundError` and `json.JSONDecodeError` with a friendly message each.
   - `validate_ai_json(data, valid_ids)`: returns a list of problems. Checks: the four keys exist (catch `KeyError`); every complaint ID is real, appears once, and none is missing; `expectation` is allowed; `suggested_response` is not empty and between 40 and 400 characters; each recurring concern has a concern text and at least two real IDs; the two lists are not empty.
   - `find_risky_replies(data)`: returns warnings for replies containing a risky phrase. These are warnings for you to review, not automatic errors.
   - `count_expectations(data)`: returns a dictionary of expectation counts.
6. In `main.py`, after the summary, load the JSON (3rd optional path, default `ai\outputs\ai_analysis.json`), print the problems, the warnings and the expectation counts.
7. Create the two test JSON files. For `bad_ai_json_test.json`, copy the real file and then: delete one complaint, add an unknown ID `C999`, set one expectation to `money`, empty one reply, and give one recurring concern only one ID. For `bad_ai_json_syntax_test.json`, copy the real file and delete one closing bracket.
8. Update `ai/outputs/validation_log.md` with two new sections:
   - **Replies:** one row per complaint. Check the reply fits the complaint, promises nothing that was not stated, and the expectation fits. Add a verdict (Verified, Corrected or Rejected). Review every risky-phrase warning.
   - **JSON analysis content:** check each recurring concern (at least two IDs really mention it), improvement area and recommendation against the source complaints. Add a verdict for each.
9. Run the tests, then commit:
   ```
   git add .
   git commit -m "Add structured AI JSON, validation and response suggestions"
   git push
   ```

## Acceptance criteria

- [ ] `ai_analysis.json` is valid JSON with all four keys and 24 complaint objects with unique, real IDs.
- [ ] Every complaint has an allowed expectation and a suggested reply (so all seven AI tasks are covered across Tickets 5 and 6).
- [ ] Raw JSON replies are saved unedited and committed before the merged file.
- [ ] Every recurring concern lists at least two real IDs.
- [ ] Python reports problems in the bad test files without crashing.
- [ ] Python flags risky phrases as warnings.
- [ ] The validation log has a verdict for every reply and every analysis item, and each warning is reviewed.
- [ ] No reply promises an amount, date or action not in the complaint (or it is marked Corrected or Rejected).

## Tests

| Check | Command | Expected |
|---|---|---|
| Good file | `python src\main.py data\raw\complaints.csv ai\outputs\chatgpt_results.csv ai\outputs\ai_analysis.json` | No problems, expectation counts printed |
| Content errors | `python src\main.py data\raw\complaints.csv ai\outputs\chatgpt_results.csv tests\fixtures\bad_ai_json_test.json` | Missing complaint, `C999`, bad expectation, empty reply and one-ID concern all reported, no traceback |
| Syntax error | `python src\main.py data\raw\complaints.csv ai\outputs\chatgpt_results.csv tests\fixtures\bad_ai_json_syntax_test.json` | Friendly "not valid JSON" message, no traceback |
| Missing file | `python src\main.py data\raw\complaints.csv ai\outputs\chatgpt_results.csv data\none.json` | Friendly message, no traceback |
| Reply count | `(Get-Content ai\outputs\ai_analysis.json \| ConvertFrom-Json).complaints.Count` | `24` |
| Risky phrase | Temporarily add "full refund" to a reply in a copy of the JSON and run on it | A warning appears |
| Earlier work | `python src\main.py` | Tickets 2–4 output unchanged |
