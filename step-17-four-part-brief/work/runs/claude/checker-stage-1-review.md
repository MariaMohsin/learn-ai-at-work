# Check of payment-matching.csv (stage 1)

Checked on 16 December 2026 with the work-checker skill. The numbers come from the code reports listed below (no AI in them, saved unedited). The leads in part 2 are Claude's reading: check each quote yourself before you act on it.

**What I checked:** stage 1 of the run against `step-01-first-whole-job/work/claude/payment-matches.csv`, with `step-09-month-end-setup/work/month-end/corrections.csv` to explain differences, as of 2 November 2026.
**How the files reached the code:** run in your folder. The checker reads the control totals at the top of `payment-matching.csv` as the table, so the compare used `payment-matching-rows.csv`, a copy of the rows below them.

## 1. What the code found

| Report | Exceptions |
| --- | --- |
| [`checker-stage-1.md`](checker-stage-1.md) (by payment) | 7 |
| [`checker-stage-1-invoices.md`](checker-stage-1-invoices.md) (by invoice) | 7 |
| [`checker-stage-1-step3-totals.md`](checker-stage-1-step3-totals.md) | 0 |
| [`checker-stage-1-run-totals.md`](checker-stage-1-run-totals.md) | 0 |
| [`checker-stage-1-corrections-total.md`](checker-stage-1-corrections-total.md) | 0 to explain; sum of corrections is 3,665.61 |

- [ ] **"The totals differ by 3,665.61"** (both compares). Likely because step 3 was done before the corrections; the code gives the same figure, 3,665.61, as the sum of `corrections.csv`.
- [ ] **"The row counts differ: 43 against 42"** and **"PAY-9038 appears 2 times in the first file"**. Likely because the run has one row per invoice and PAY-9038 pays two.
- [ ] **"The row counts differ: 39 against 34"** (by invoice). Likely because the run allocates to the five invoices in the next lead.
- [ ] **"INV-4197 is only in the first file"**, also INV-4220, INV-4242, INV-4247 and INV-4256. Likely because each is in `corrections.csv`; check each row there.
- [ ] **"PAY-9035: `Allocated amount` is '50.49' in the first file and '0.00' in the second"**, and the same kind of line for PAY-9036, PAY-9037 and PAY-9038. Likely because the corrections settled them.

## 2. Claude's review: leads to check yourself

- [ ] **The same payments need a person.** PAY-9035 to PAY-9042 are "needs a person" in step 3, and each is listed for review or confirmed in the run. Check the eight IDs line by line.
- [ ] **PAY-9039 possible duplicate.** Quote: "INV-4215 was already settled by PAY-9001 in this file. Possible duplicate payment." (`payment-matches.csv`, PAY-9039).
- [ ] **Station Square email.** The run lists it on PAY-9036. Quote: "Please refund the 120.00 difference today." (`copperleaf/emails/03-station-square-refund-request.md`). Check policy 9.4 and take it to Rosa.
- [ ] **Weak spot in the format.** The totals sit above the header in the same CSV, so a tool can't read the table directly. The brief's line "Each result opens with its control totals" (`brief.md`, Format) leaves this open.

## 3. Not checked

- The run's total received (31,367.91 in its header) and its status counts by payment: the code totals rows, and PAY-9038 has two.
- Unallocated 1,917.76 in the run's header.

## 4. Your decisions

- [ ] Are the seven exceptions explained by the corrections? Log it.
- [ ] Is Stage 1 approved, so stages 2 and 3 can start?
