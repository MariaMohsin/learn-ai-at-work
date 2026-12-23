# Check of step-22-governance/work/de-identified/customers-for-analysis.csv

Checked on 2026-12-22 with the work-checker skill. The numbers come from the code reports (saved unedited). The leads in part 2 are Claude's reading: check each one yourself.

**What I checked:** the new file against `copperleaf/customers.csv`, matched on `customer_id`, all rows.
**How the files reached the code:** run in your folder.

## 1. What the code found

| Report | Exceptions |
| --- | --- |
| [`checker-de-identified.md`](checker-de-identified.md) (compare) | 0 |
| [`checker-de-identified-inspect.md`](checker-de-identified-inspect.md) (inspect) | 0 |

30 rows in each file, 30 IDs in both. The new file's columns are `customer_id`, `type`, `credit_limit`, `payment_terms_days`, `account_status`.

## 2. Claude's review: leads to check yourself

- [ ] **A customer can still be recognised.** `C001,Hotel group,25000,30,Active - under review` (line 2). The inspect report shows 13 types; check whether "Hotel group" appears only once. If so, the type and limit point to one customer.
- [ ] **A column may not be needed.** `payment_terms_days` totals 900.00 with 1 distinct value: every customer has the same terms. Decide whether the analysis needs it.

## 3. Not checked

The checker did not search the text for `@` or customer names. Do that with Ctrl+F.

## 4. Your decisions

- [ ] Whether to keep `type` and `payment_terms_days`.
