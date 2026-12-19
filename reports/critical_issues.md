# Critical Issues

## How the candidates were chosen

Candidates come from ChatGPT's five recurring concerns, which are Verified in `ai/outputs/validation_log.md`, and from its recommendation on product safety (Rec 4, also Verified). I split the safety complaints (C003, C013) out of "Product quality" so a tie is avoided and the safety risk is visible. The evidence IDs are the ones the log says really fit. The log marks C023 as only a spelling fix, so it is left out of the account issue. Mild cases the log still accepts (C009, C016, C018) stay in.

Columns:
- **High-priority:** how many of the evidence complaints have my assigned priority High. These agree with the assigned category and priority counts in `python_summary.txt` (Payment 2, Delivery 2, Product Defect 2, Customer Service 1, Account Problem 1).
- **Repeats:** how many complaints are in the evidence list.
- **Damage:** 3 = money lost or safety risk, 2 = order or service blocked, 1 = trust lost or small inconvenience. This is my own score for the worst case in the list.

## Scoring table

| Rank | Issue | High-priority | Repeats | Damage | Evidence |
|---|---|---|---|---|---|
| 1 | Delivery delays and missing orders | 2 | 5 | 2 | C002, C007, C012, C016, C021 |
| 2 | Payment and refund problems | 2 | 4 | 3 | C001, C006, C011, C020 |
| 3 | Unsafe electrical products | 2 | 2 | 3 | C003, C013 |
| 4 | Poor customer support | 1 | 6 | 1 | C004, C009, C012, C014, C018, C022 |
| 5 | Account and login difficulties | 1 | 3 | 2 | C005, C010, C019 |
| 6 | Other product quality problems | 0 | 2 | 1 | C008, C017 |

Ranking rule: High-priority count first, then repeats, then damage. Ranks 1 to 3 all have 2 High-priority complaints, so repeats decide the order (5, 4, 2).

## The three critical issues

### 1. Delivery delays and missing orders (C002, C007, C012, C016, C021)
Parcels arrive late or never. C007 was marked delivered but never arrived, and C021 waited nine days for baby milk and bought it elsewhere.

### 2. Payment and refund problems (C001, C006, C011, C020)
Customers lose money or wait for it. C001 was charged twice, C011 is three weeks past a seven-day refund promise, C020 had money deducted while the order shows unpaid, and C006 was charged 3900 instead of 3500.

### 3. Unsafe electrical products (C003, C013)
A kettle sparked and smelled of burning (C003), and a charger overheated and melted the plug (C013). Both are fire risks. Python missed both: C003 got Needs Review and C013 got Payment Issue with Low priority.

## Checks done

- Every ID above exists in `complaints.csv`, and I re-read each complaint to confirm it says what is claimed.
- Only Verified items from the validation log were used.
- Python's counts and ChatGPT's concerns agree on the High-priority numbers.
- Sensitivity: if ChatGPT's own urgency ratings were used instead of my assigned priority, Customer support would also get 2 High (C012, C014) and its 6 repeats would put it above the safety issue. I used my assigned priority because the log found ChatGPT over-rated C012, C019 and C020.
