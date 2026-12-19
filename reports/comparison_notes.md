# Comparison Notes

Source: `data/processed/comparison.csv` (24 complaints). Reasons for ChatGPT mistakes follow `ai/outputs/validation_log.md`.

## Agreement

| Pair | Agree | Percent |
|---|---|---|
| Category: Python vs assigned | 18 of 24 | 75.0% |
| Category: ChatGPT vs assigned | 23 of 24 | 95.8% |
| Category: Python vs ChatGPT | 17 of 24 | 70.8% |
| Urgency: ChatGPT vs assigned | 20 of 24 | 83.3% |

## Category mismatches (7 complaints)

| ID | Assigned | Python | ChatGPT | Reason |
|---|---|---|---|---|
| C003 | Product Defect | Needs Review | Product Defect | Missing keyword. "Sparked", "burning" and "unsafe" are not in the Product Defect list, so nothing matched. |
| C011 | Payment Issue | Needs Review | Payment Issue | More than one issue in the complaint. "Refund" (Payment) and "account" (Account Problem) tie at one match each. |
| C013 | Product Defect | Payment Issue | Product Defect | Missing keyword. "Overheated" and "melted" are not listed. The only hit is "charge" inside "charger". |
| C015 | Payment Issue | Payment Issue | Account Problem | ChatGPT made a mistake. The complaint is about the invoice, so Payment Issue fits better (validation log: Corrected). |
| C017 | Product Defect | Payment Issue | Product Defect | More than one issue in the complaint. It asks for a replacement or a refund, and "refund" is the only keyword found. "Stain" and "colour" are not listed. |
| C022 | Customer Service | Needs Review | Customer Service | Missing keyword. The customer describes being transferred in everyday words, and none of them is listed. |
| C024 | Product Defect | Needs Review | Product Defect | Missing keyword. "Dented", "box" and "packaging" are not listed. The assigned label is also arguable, because the product works and this is packaging feedback. |

## Urgency differences (ChatGPT vs assigned, 4 complaints)

| ID | Assigned | ChatGPT | Reason |
|---|---|---|---|
| C012 | Moderate | High | ChatGPT made a mistake. Two days late, no deadline, no money or safety issue (validation log: Corrected). |
| C015 | Low | Moderate | ChatGPT made a mistake. No deadline and nothing is blocked (validation log: Corrected). |
| C019 | Moderate | High | ChatGPT made a mistake. Cannot sign in, but no deadline or pending order is stated (validation log: Corrected). |
| C020 | Moderate | High | ChatGPT made a mistake per the validation log: the customer only asks for a check and gives no deadline. Arguable, because money was deducted. |

## Overall pattern

Python missed six complaints. Four are missing keywords (C003, C013, C022, C024) and two mix more than one issue (C011, C017). Python is consistent but it only counts words, so it cannot read meaning. ChatGPT matched my category 23 times out of 24 and got only C015 wrong. ChatGPT's urgency was higher than mine in all four differences and never lower, so it tends to over-rate urgency.
