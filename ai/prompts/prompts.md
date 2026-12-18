# Prompts used with ChatGPT Free

Every prompt is saved word for word. Date used: 2026-12-17 (change this if you run it on another day).
Complaints were sent as ID and text only. No category, priority, name or Python result was shared.

## Prompt A: classification and urgency (new chat for each batch)

Used with `batch1_input.txt`, `batch2_input.txt` and `batch3_input.txt`.

You are helping analyse customer complaints for a small online shop. Each line below starts with a Customer ID. Use only the text given. Do not invent details. For each complaint give: ai_category (exactly one of: Payment Issue, Delivery Delay, Product Defect, Customer Service, Account Problem), ai_urgency (exactly High, Moderate or Low) and ai_reason (one short line, no commas). Return only CSV text in a code block. The first line must be: customer_id,ai_category,ai_urgency,ai_reason. Then one line per complaint and nothing else.

[batch pasted here]

| Batch | Chat | Date | Notes |
|---|---|---|---|
| 1 (C001-C008) | new chat | | |
| 2 (C009-C016) | new chat | | |
| 3 (C017-C024) | new chat | | |

## Prompt B: analysis (new chat, all 24 complaints)

Below are 24 customer complaints. Use only this text and do not invent facts. Give me: (1) recurring concerns, each backed by at least two Customer IDs; (2) what customers expect (refund, replacement, apology, fix), with IDs; (3) areas where the business should improve; (4) 5 to 8 practical recommendations. Keep it short and list Customer IDs as evidence.

[all 24 complaints pasted here]

| Chat | Date | Notes (for example: split into batches because of the free plan limit) |
|---|---|---|
| new chat | | |
