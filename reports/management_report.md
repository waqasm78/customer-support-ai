# Management Report: Customer Complaint Analysis

## Purpose

This report shows which customer complaints matter most and what to fix first. It compares a simple Python program with ChatGPT, and a person checked the AI's answers.

## Data used

I wrote 24 fictional complaints myself. No real customers are involved. Each complaint has an ID, a category and a priority (High, Moderate or Low) that I set.

## Key numbers

- 24 complaints were loaded and none were skipped.
- By category: Payment 5, Delivery 5, Product Defect 5, Customer Service 5, Account 4.
- By priority: 8 High, 9 Moderate, 7 Low.
- 8 complaints are urgent.
- The average complaint is 25.8 words long.

## Python vs ChatGPT

Python follows keyword rules. It counts words and cannot understand meaning. When no category wins clearly, it says "Needs Review". That means a person must look at it.

| Comparison | Agreement |
|---|---|
| Python category vs my category | 75.0% (18 of 24) |
| ChatGPT category vs my category | 95.8% (23 of 24) |
| Python vs ChatGPT category | 70.8% (17 of 24) |
| ChatGPT urgency vs my priority | 83.3% (20 of 24) |

Python got 6 categories wrong. Four were missing keywords (C003, C013, C022, C024) and two mixed more than one issue (C011, C017). Python gave 4 complaints "Needs Review". ChatGPT got only one category wrong (C015, an invoice complaint). Its urgency was higher than mine in all 4 differences (C012, C015, C019, C020) and never lower, so it tends to over-rate urgency.

## Three critical issues

I ranked issues by High-priority complaints first, then how often they repeat, then customer damage.

1. **Delivery delays and missing orders** (C002, C007, C012, C016, C021). C007 was marked delivered but never arrived. C021 waited nine days for baby milk.
2. **Payment and refund problems** (C001, C006, C011, C020). C001 was charged twice. C011 waited three weeks for a refund promised in seven days. C020 paid but the order shows unpaid.
3. **Unsafe electrical products** (C003, C013). A kettle sparked and a charger melted its plug. Both are fire risks. Python missed both.

## Action plan

| Issue | Action | Owner | Timeframe |
|---|---|---|---|
| Delivery | Send tracking updates and check "delivered" orders | Delivery Operations Team | 90 days |
| Payment | Flag double charges and price mismatches | Payments Team | 30 days |
| Unsafe products | Stop sales and test the products | Product Safety and Quality Team | Immediate |

The full table with success measures is in `reports/action_plan.md`.

## Limits of the analysis

- There are only 24 complaints, and they are fictional, so the results are not statistics.
- I wrote the complaints and the labels, which may bias the comparison.
- The Python rules are simple and were locked before the AI work.
- ChatGPT can be wrong, and it may answer differently on another run. A person checked every answer, and the wrong ones are logged.
- The ranking uses my priorities. With ChatGPT's urgency, Customer Support would also have 2 High complaints, and it repeats the most, so it could rank higher than the safety issue.

## Next steps

1. Start the three actions above.
2. Test the Python rules on more complaints.
3. Check again in 30 days whether the complaints have dropped.
