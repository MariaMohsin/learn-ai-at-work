# Checker report: step-17-four-part-brief/work/runs/claude/payment-matching-rows.csv against step-01-first-whole-job/work/claude/payment-matches.csv

Made by `the work-checker skill (scripts/check.py)` on 2026-12-16 18:28. It is a fixed set of rules, with no AI in it: the same files always give the same report. Don't edit this file; run the checker again instead.

**Inputs:** first: `step-17-four-part-brief/work/runs/claude/payment-matching-rows.csv`; second: `step-01-first-whole-job/work/claude/payment-matches.csv`; matched on `Payment ID` = `payment_id`

## Exceptions to look into (7)

- [ ] The totals differ by 3,665.61
- [ ] The row counts differ: 43 against 42
- [ ] PAY-9038 appears 2 times in the first file
- [ ] PAY-9035: `Allocated amount` is '50.49' in the first file and '0.00' in the second
- [ ] PAY-9036: `Allocated amount` is '281.05' in the first file and '0.00' in the second
- [ ] PAY-9037: `Allocated amount` is '495.46' in the first file and '0.00' in the second
- [ ] PAY-9038: `Allocated amount` is '1395.69' in the first file and '0.00' in the second

## Results

| | First | Second |
| --- | --- | --- |
| Rows | 43 | 42 |
| Total of `Allocated amount` / `amount_applied` | 29,450.15 | 25,784.54 |
| Keys in both | 42 | |

## Files read

Each file's size, line count and fingerprint, so you can confirm the checker read your copy:

- `step-17-four-part-brief/work/runs/claude/payment-matching-rows.csv`: 8,518 bytes, 44 lines, sha256 c6f6f128901f
- `step-01-first-whole-job/work/claude/payment-matches.csv`: 5,383 bytes, 43 lines, sha256 b9abc74c70b1

Seal (lets `stepcheck` confirm this report is unedited): f7ae1f021bfe388c
