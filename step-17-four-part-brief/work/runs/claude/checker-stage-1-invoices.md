# Checker report: step-17-four-part-brief/work/runs/claude/payment-matching-rows.csv against step-01-first-whole-job/work/claude/payment-matches.csv

Made by `the work-checker skill (scripts/check.py)` on 2026-12-16 18:28. It is a fixed set of rules, with no AI in it: the same files always give the same report. Don't edit this file; run the checker again instead.

**Inputs:** first: `step-17-four-part-brief/work/runs/claude/payment-matching-rows.csv` where Invoice ID!=; second: `step-01-first-whole-job/work/claude/payment-matches.csv` where invoice_no!=; matched on `Invoice ID` = `invoice_no`

## Exceptions to look into (7)

- [ ] The totals differ by 3,665.61
- [ ] The row counts differ: 39 against 34
- [ ] INV-4197 is only in the first file
- [ ] INV-4220 is only in the first file
- [ ] INV-4242 is only in the first file
- [ ] INV-4247 is only in the first file
- [ ] INV-4256 is only in the first file

## Results

| | First | Second |
| --- | --- | --- |
| Rows | 39 | 34 |
| Total of `Allocated amount` / `amount_applied` | 29,450.15 | 25,784.54 |
| Keys in both | 34 | |

## Files read

Each file's size, line count and fingerprint, so you can confirm the checker read your copy:

- `step-17-four-part-brief/work/runs/claude/payment-matching-rows.csv`: 8,518 bytes, 44 lines, sha256 c6f6f128901f
- `step-01-first-whole-job/work/claude/payment-matches.csv`: 5,383 bytes, 43 lines, sha256 b9abc74c70b1

Seal (lets `stepcheck` confirm this report is unedited): 8cda9c1f96fc7b4c
