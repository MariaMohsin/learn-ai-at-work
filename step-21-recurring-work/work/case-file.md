# Case file: Copperleaf receivables

**Latest known as of Monday 2 November 2026.** Written 22 December 2026 for step 21 from my step 9 work (`october-report.md`, `corrections.csv`), `copperleaf/invoices.csv` and `copperleaf/emails/02-brickyard-dispute.md`.

**How to use it.** Each run reads this file first, then checks the live files. It shows what was last known, with its date, not what is true now: if it disagrees with `invoices.csv`, the payments files or `corrections.csv`, the live file wins and the difference goes to Rosa. A run only adds proposals to the **Run log** at the bottom. A person reads them and moves what is right into the sections above. It holds no bank details and no contact names (policy 10.2).

## Confirmed allocations (from `step-09-month-end-setup/work/month-end/corrections.csv`, all dated 2 November 2026)

| Payment | Payer | Applied to | Amount | Confirmed by | Note |
|---|---|---|---|---|---|
| PAY-9037 | Riverside Deli | INV-4220 | 495.46 | Ben | Reference on the payment was "OCT STATEMENT", not an invoice number. Confirmed by phone. Fully applied, so not unallocated |
| PAY-9035 | Bluebell Tea House | INV-4247 | 50.49 | Rosa | Part payment. 50.50 stays open on INV-4247 |
| PAY-9036 | Station Square Kiosks | INV-4242 | 281.05 | Rosa | The extra 120.00 is held as unallocated (policy 8.1), listed below |
| PAY-9038 | Westgate College Catering | INV-4197 and INV-4256 | 1,395.69 and 1,442.92 | Rosa | Per the payer's remittance |

## Unallocated payments, for Ben (policy 8.1, 8.2): 5 payments, 1,917.76

| Payment | Payer | Reference | Amount | Why it is unallocated |
|---|---|---|---|---|
| PAY-9036 | Station Square Kiosks | INV-4242 | 120.00 | Remainder after the confirmed 281.05 |
| PAY-9039 | Sunny Side Diner | INV-4215 | 792.45 | No exact match |
| PAY-9040 | Quarry Lane Café | INV-4122 | 152.91 | No exact match |
| PAY-9041 | KESTREL EVENTS LTD | KESTREL 2211 | 640.00 | No exact match |
| PAY-9042 | Little Fern Café | INV-9999 | 212.40 | No exact match |

Ben contacts each customer within 5 working days (8.2). No contact is recorded in the files I have. Nothing here has been applied to an invoice.

## Disputed invoices (policy 6.1, 6.2)

| Invoice | Customer | Amount | Due | Status | What we know |
|---|---|---|---|---|---|
| INV-4199 | Brickyard Bistro (C004) | 1,084.06, nothing paid | 30 September 2026 | Disputed | Email of 2 October 2026: four of six cases of takeaway cups arrived crushed and wet, were sent back on 1 September with a returns note the driver signed, and the customer asks for a credit note for the four cases, then will pay the rest. Reminders on this invoice are stopped (6.2). No payment is applied to it unless `corrections.csv` confirms one. No credit note decision or dispute log entry was found in the files I read. A credit note up to 500 is Ben's; above 500 is Rosa's (6.3) |

## Open decisions for people (as of 2 November 2026)

- **Harbourline Hotels Group (C001)** meets the hold rule: INV-4141 is 72 days overdue (4.1). Ben proposes, Rosa approves (4.3). The account's status in `customers.csv` is "Active - under review", not "Active", which goes to Rosa. Meeting the rule is not a hold.
- **INV-4161** (Harbourline, 1,115.12) is at the final-notice stage, 58 days overdue. Rosa signs and sends any final notice (5.1, 11).

## Run log (proposals from runs, awaiting review)

Each entry: date, job, file or run, what was found, status. A run adds entries only. A person reviews them. Nothing in this section is confirmed.

- 2026-12-22 · Unmatched payment check · `payments-2026-11-03.csv` (run by hand in the `learn-ai-at-work` chat, simulated) · PAY-9043, Harbour Line Hotels, 1,414.76, reference "HARBOURLINE OCT": **unallocated, not applied**. Payer name and reference do not match exactly. Lead only, not a match: INV-4141 has the same open amount (Harbourline Hotels Group, C001, status "Active - under review"). Ben to contact the customer within 5 working days (8.2). · Proposed, awaiting Ben.
