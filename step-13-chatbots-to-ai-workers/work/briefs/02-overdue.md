# Brief 2: A spreadsheet (customers with an overdue invoice)

## Brief

```
From step-04-three-deliverables/work/claude/figures.csv, make a spreadsheet of every customer with an overdue invoice, with balance, overdue amount and oldest days overdue, saved as step-13-chatbots-to-ai-workers/work/briefs/02-overdue.xlsx.
```

## Result

Saved as `02-overdue.xlsx` in this folder.

The named file does not exist (`step-04-three-deliverables` has no `work/` folder). The source used was `step-02-three-deliverables/work/claude/figures.csv`, my checked figures (40 invoices, total 36,878.25).

Eight customers have an overdue invoice. The sheet shows 17,765.64 overdue in total and 22,009.87 of balance for those eight.

| Customer | Balance | Overdue amount | Oldest days overdue |
|---|---|---|---|
| C001 Harbourline Hotels Group | 10,211.79 | 10,211.79 | 72 |
| C019 Westgate College Catering | 4,699.53 | 3,978.99 | 15 |
| C024 Maple Court Care Home | 2,417.84 | 1,487.44 | 16 |
| C025 Fig & Honey Patisserie | 1,316.03 | 708.88 | 8 |
| C010 Riverside Deli | 1,144.43 | 495.46 | 17 |
| C030 Seven Bridges Hostel | 341.14 | 341.14 | 19 |
| C009 Pocket Espresso Bar | 339.22 | 339.22 | 37 |
| C005 Morning Tide Coffee | 1,539.89 | 202.72 | 5 |
| **Total** | **22,009.87** | **17,765.64** | |

Choices made, which I should confirm or change:
- Balance means everything the customer owes, due or not yet due (policy Appendix B).
- The disputed invoice INV-4199 (Brickyard Bistro, 1,084.06, 33 days past due) is left out of overdue, so Brickyard has no row (policy 6.2).
- The numbers are formulas on a `Figures` sheet that holds a copy of the source file. The list of customers was chosen in Python.

## Check prompt and its answer

(Paste the check prompt here after Claude has run it, then Claude's answer.)

## My own check

(Re-add one total and open one source row. Write what I did and found, in my own words.)
