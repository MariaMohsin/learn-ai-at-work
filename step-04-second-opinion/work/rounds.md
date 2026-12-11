# Step 04: Rounds

## Round 1

Reviewer's grades for `bank-summary.md` against `goal.md`. A grade is an opinion; the human fact check still has to be done.

| Criterion | Grade |
| --- | :---: |
| 1. Totals and age bands | 3 |
| 2. Largest single exposure | 3 |
| 3. What the policy does about late accounts | 3 |
| 4. True to the sources | 3 |
| 5. Clear to a bank, on one page | 2 |

**Result: passes** (every criterion is at least 2, and no wrong or untraceable figure or claim was found).

### 1. Totals and age bands: 3

> "| **Total overdue** | **17,765.64** | **48.2%** |"

> "| Disputed by the customer (33 days past due) | 1,084.06 | 2.9% |"

Date, total, overdue total, every band, not yet due and disputed are in one table with shares. 12,441.91 + 3,908.97 + 1,414.76 + 0.00 = 17,765.64, and adding 1,084.06 and 18,028.55 gives 36,878.25. Line 6, "Overdue, excluding a disputed invoice", keeps the dispute out of the overdue figure.

### 2. Largest single exposure: 3

> "Harbourline Hotels Group owes 10,211.79: 27.7% of the total owed and 57.5% of the overdue amount. Its oldest invoice, for 1,414.76, is 72 days overdue."

Right customer, balance, both shares and age of the oldest invoice. Line 7, "all of it overdue", gives the overdue part.

### 3. What the policy does about late accounts: 3

> "**Harbourline has passed the 60-day trigger.** This summary states the policy's rules. It does not confirm which reminders have been sent or whether a hold has been approved."

Reminder steps, hold trigger, meaning of a hold, who proposes and approves, and disputes are all there, and no action is claimed to have happened.

### 4. True to the sources: 3

> "Sources: `figures.csv` (open invoices as of 2 November 2026); `credit-and-collections-policy.md` (version 4.0)."

Every figure matched or recalculated from `figures.csv`. Policy claims match sections 2.1, 4.1, 4.2, 4.3, 5.1 and 6.2 of version 4.0, each cited. Line 44 separates rules from what has been done.

### 5. Clear to a bank, on one page: 2

> Earns it: "- **Largest single exposure:** Harbourline Hotels Group, 10,211.79, all of it overdue"

> Loses the 3: "Sources: `figures.csv` (open invoices as of 2 November 2026); `credit-and-collections-policy.md` (version 4.0)."

The three headline facts are in the first lines, with no customer codes or invoice numbers. But the file names are internal, no currency is given for any amount, and line 44 leaves a banker asking whether Harbourline is on hold. At about 400 words it should fit on one page; this has not been checked on a rendered page.

### Figures checked against figures.csv

40 invoice rows. Days overdue recalculated from each due date to 2 November 2026; all agree, and each undisputed row is in the right band.

| Figure in the summary | Recalculated | Result |
| --- | --- | --- |
| Total owed 36,878.25 | 36,878.25 | Matches |
| Overdue 17,765.64 (48.2%) | 17,765.64 (48.17%) | Matches |
| 1 to 30: 12,441.91 (33.7%) | 12,441.91 (33.74%) | Matches |
| 31 to 60: 3,908.97 (10.6%) | 3,908.97 (10.60%) | Matches |
| 61 to 90: 1,414.76 (3.8%) | 1,414.76 (3.84%) | Matches |
| Over 90: 0.00 (0.0%) | no rows | Matches |
| Disputed 1,084.06 (2.9%), 33 days | 1,084.06 (2.94%), 33 days | Matches |
| Not yet due 18,028.55 (48.9%) | 18,028.55 (48.89%) | Matches |
| Harbourline 10,211.79, all overdue | 10,211.79, all past due | Matches; largest customer balance |
| 27.7% of total, 57.5% of overdue | 27.69%, 57.48% | Matches |
| Oldest invoice 1,414.76, 72 days | 1,414.76, 72 days | Matches; `copperleaf/invoices.csv` shows nothing paid on it |

### Three changes that would most improve it

1. **Say where Harbourline's hold stands (line 44).** This is the first thing a bank would ask about 57.5% of the overdue money. Rosa needs to confirm whether a hold has been proposed or approved. The writer must not guess: until she confirms, keep the present caveat. Section 4.3 also says the Owner is told the same day for a customer whose limit is above 10,000.
2. **State the currency once, near the top.** Rosa should supply it. Neither `figures.csv` nor the policy names one, so the writer must not invent it.
3. **Name the sources in plain English (line 48),** for example: "Copperleaf Supply's list of unpaid invoices at 2 November 2026, and its Credit and Collections Policy, version 4.0."

Smaller point: line 38 puts the hold at day "60" while line 40 says "more than 60 days overdue". Both follow the policy (sections 5.1 and 4.1), but a banker may read them as different triggers.
