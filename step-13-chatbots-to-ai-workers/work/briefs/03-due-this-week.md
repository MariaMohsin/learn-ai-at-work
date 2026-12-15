# Brief 3: Invoices falling due 2 to 6 November 2026

## Brief

```
From figures.csv, list every open invoice that falls due from Monday 2 to Friday 6 November 2026, with customer, amount and due date, and the total.
```

## Result

Two open invoices fall due in the week, **869.02** in all.

| Invoice | Customer | Amount open | Due date |
|---|---|---|---|
| INV-4247 | Bluebell Tea House (C016) | 50.50 | 2026-11-04 |
| INV-4251 | Corner Cup Coffee Co. (C026) | 818.52 | 2026-11-06 |
| **Total** | | **869.02** | |

Source: `step-02-three-deliverables/work/claude/figures.csv` (my checked figures), rows whose `due_date` is from 2026-11-02 to 2026-11-06. The step 13 README names `step-04-three-deliverables/work/claude/figures.csv`, which does not exist, so I used the step 02 folder.

Notes:
- INV-4247's 50.50 is what is left after a part payment (PAY-9035 paid 50.49 of 100.99).
- The nearest invoices outside the week are INV-4245 (due 2026-10-31, already overdue) and nothing due between 7 and 10 November.

## Check prompt and its answer

(Paste the check prompt here after Claude has run it, then Claude's answer.)

## My own check

(Re-add one total and open one source row. Write what I did and found, in my own words.)
