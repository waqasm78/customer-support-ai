# Data Notes

For my own use. **Never give this file to ChatGPT or any other AI tool.** It lists which complaints are mixed or messy, and sharing it would spoil the independent AI test.

## Statement

All data in this folder is fictional. Names, complaints and amounts are made up. There are no real customers, phone numbers, emails, addresses, card numbers or order numbers.

## Fields in `complaints.csv`

| Field | Meaning | Rule |
|---|---|---|
| `customer_id` | Unique ID | `C` + 3 digits, `C001` to `C024` |
| `customer_name` | Fictional customer name | 2–50 characters |
| `query_category` | My label for the type of complaint | Payment Issue, Delivery Delay, Product Defect, Customer Service or Account Problem |
| `complaint_priority` | My label for how serious it is | High, Moderate or Low |
| `complaint_text` | The written complaint | 20–400 characters, no commas |

## Mix of the 24 complaints

| Category | High | Moderate | Low | Total |
|---|---|---|---|---|
| Payment Issue | 2 | 2 | 1 | 5 |
| Delivery Delay | 2 | 2 | 1 | 5 |
| Product Defect | 2 | 2 | 1 | 5 |
| Customer Service | 1 | 2 | 2 | 5 |
| Account Problem | 1 | 1 | 2 | 4 |
| **Total** | 8 | 9 | 7 | 24 |

## Mixed or unclear complaints

These mention more than one kind of problem, so Python and ChatGPT may label them differently from me.

| ID | My category | Also mentions |
|---|---|---|
| C005 | Account Problem | A delivery address change |
| C007 | Delivery Delay | A refund (payment) |
| C011 | Payment Issue | Closing the account |
| C012 | Delivery Delay | Support ignoring messages (customer service) |
| C017 | Product Defect | A refund (payment) |

## Messy complaints

These have extra spaces or ALL CAPS words, to test the cleaning step.

| ID | What is messy |
|---|---|
| C004 | Double spaces |
| C014 | ALL CAPS words (RUDE, VERY ANGRY) |
| C021 | Double space and ALL CAPS words (STILL, URGENTLY) |

## Words used for the same problem

Late deliveries are described as "late", "delayed", "never arrived" and "not been delivered". Payment problems use "charged", "deducted", "refund" and "invoice". This tests whether keyword rules catch different wording.

## `bad_records_test.csv`

Each row breaks one rule. The program should skip it and say why.

| ID | Problem |
|---|---|
| C101 (first row) | Valid row, should be accepted |
| C102 | Empty customer name |
| C103 | Invalid priority (`Urgent`) |
| C104 | Invalid category (`Billing`) |
| C101 (second row) | Duplicate ID |
| C106 | Complaint under 20 characters |
