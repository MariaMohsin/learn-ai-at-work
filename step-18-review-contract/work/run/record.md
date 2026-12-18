# Run record: stage 1, payment matching

Run of `step-18-review-contract/work/brief.md`, as of Monday 2 November 2026. This was run in the Step 18 chat, **not** a fresh thread: the same chat helped write the review contract.

## Files read for the matching
- `copperleaf/payments-week-44.csv`
- `copperleaf/invoices.csv`
- `copperleaf/customers.csv`
- `copperleaf/policies/credit-and-collections-policy.md` (version 4.0)
- `step-09-month-end-setup/work/month-end/corrections.csv`
- `copperleaf/emails/01-harbourline-payment-delay.md`, `02-brickyard-dispute.md`, `03-station-square-refund-request.md`, `04-westgate-remittance.md` (information only)

## Other files read earlier in this chat
- `AGENTS.md`
- `copperleaf/README.md` (first 80 lines)
- `step-18-review-contract/README.md` (first 140 lines; it names INV-4118 and INV-4199 as checks)
- `step-18-review-contract/work/brief.md`, `review-contract.md`
- `skills/work-checker/scripts/check.py` (only how it reads CSV files)

## Seen by name only, not opened
- A folder listing showed `copperleaf/archive/credit-limits-2025.csv`, and another showed the earlier run files in Step 17. None were opened.

## Steps
1. Checked that the review contract was committed (6ca5ed9) before the run.
2. Read the files above.
3. Applied the rows in `corrections.csv` first; matched other payments where the reference, customer and open amount all agree.
4. Held everything else unallocated.
5. Wrote `payment-matching.csv` and `payment-matching-summary.md`. The totals sit in the summary file so that the CSV keeps its header on line 1 for the checker.
6. Stopped. Stages 2 and 3 not started. Nothing sent, and no source file changed.
