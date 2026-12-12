Sources: `step-02-three-deliverables/work/claude/figures.csv` (open items) and `copperleaf/policies/credit-and-collections-policy.md` version 4.0 (effective 1 March 2026), sections 4, 5 and 6.2. Prepared by a scheduled run on 11 December 2026 (last rechecked on 12 December 2026 at about 09:15 UTC against unchanged inputs), as of Monday 2 November 2026.

# Copperleaf Supply: draft payment reminder list, as of 2 November 2026

**DRAFT ONLY. Nothing has been sent and no customer has been contacted.** Under policy 5.2 and 5.3, a person checks each line against the ledger and then reads and sends every reminder.

Each invoice is shown at the **highest stage it has reached** under policy 5.1: 7, 21, 35, 45 or 60 days overdue. Days overdue come from `figures.csv`, and I recounted each one from its due date to 2 November 2026.

| # | Invoice | Customer (ID) | Due date | Amount open | Days overdue | Highest stage | Action (policy 5.1) | Who |
| --- | --- | --- | --- | ---: | ---: | --- | --- | --- |
| 1 | INV-4141 | Harbourline Hotels Group (C001) | 2026-08-22 | 1,414.76 | 72 | 60 days | Place account on hold (section 4) | Finance Manager (Credit Controller proposes, 4.3) |
| 2 | INV-4161 | Harbourline Hotels Group (C001) | 2026-09-05 | 1,115.12 | 58 | 45 days | Final notice, signed by the Finance Manager | Finance Manager (Credit Controller drafts, section 11) |
| 3 | INV-4193 | Harbourline Hotels Group (C001) | 2026-09-25 | 2,583.78 | 38 | 35 days | Phone call to the customer's accounts contact | Credit Controller |
| 4 | INV-4196 | Pocket Espresso Bar (C009) | 2026-09-26 | 210.07 | 37 | 35 days | Phone call to the customer's accounts contact | Credit Controller |
| 5 | INV-4206 | Pocket Espresso Bar (C009) | 2026-10-04 | 129.15 | 29 | 21 days | Second reminder, with a statement of the account | Credit Controller |
| 6 | INV-4207 | Harbourline Hotels Group (C001) | 2026-10-04 | 2,852.39 | 29 | 21 days | Second reminder, with a statement of the account | Credit Controller |
| 7 | INV-4217 | Seven Bridges Hostel (C030) | 2026-10-14 | 341.14 | 19 | 7 days | Friendly reminder email | Credit Controller |
| 8 | INV-4220 | Riverside Deli (C010) | 2026-10-16 | 495.46 | 17 | 7 days | Friendly reminder email | Credit Controller |
| 9 | INV-4221 | Maple Court Care Home (C024) | 2026-10-17 | 1,487.44 | 16 | 7 days | Friendly reminder email | Credit Controller |
| 10 | INV-4224 | Westgate College Catering (C019) | 2026-10-18 | 3,037.99 | 15 | 7 days | Friendly reminder email | Credit Controller |
| 11 | INV-4231 | Westgate College Catering (C019) | 2026-10-24 | 941.00 | 9 | 7 days | Friendly reminder email | Credit Controller |
| 12 | INV-4234 | Fig & Honey Patisserie (C025) | 2026-10-25 | 187.61 | 8 | 7 days | Friendly reminder email | Credit Controller |

**Totals:** 12 invoices, 14,795.91 open.

| Stage | Invoices | Amount open |
| --- | ---: | ---: |
| 60 days: account on hold | 1 | 1,414.76 |
| 45 days: final notice | 1 | 1,115.12 |
| 35 days: phone call | 2 | 2,793.85 |
| 21 days: second reminder | 2 | 2,981.54 |
| 7 days: friendly reminder | 6 | 6,490.64 |

## Left out

- **INV-4199, Brickyard Bistro (C004), 1,084.06, 33 days: disputed.** Reminders stop until the dispute is settled (policy 6.2). Brickyard's other open invoice, INV-4283, is not yet due, so nothing else on that account is chased.
- **Overdue, but not yet at the 7-day stage:** INV-4237 Morning Tide Coffee (5 days, 202.72), INV-4238 Harbourline Hotels Group (5 days, 2,245.74) and INV-4245 Fig & Honey Patisserie (2 days, 521.27). They reach the friendly-reminder stage on 4, 4 and 7 November respectively.
- **Not yet due:** the 24 remaining lines in `figures.csv` (days overdue below zero).

## Points for the person who checks and sends

- **Harbourline Hotels Group (C001) is the urgent account.** It has 5 overdue invoices and is at a different stage on each one. INV-4141 at 72 days meets the hold trigger in 4.1 (more than 60 days overdue). The Credit Controller proposes the hold and the Finance Manager approves it (4.3). If Harbourline's credit limit is above 10,000, the Owner must be told the same day. I couldn't check that limit, because limits are held in `customers.csv` (3.2), which this run was not given.
- **The 10-percent-over-limit hold trigger was not checked**, for the same reason.
- **INV-4220 (Riverside Deli):** before sending, confirm against the ledger that no payment has arrived (policy 5.2). A payment may have been received but not yet matched: `step-01-first-whole-job/work/claude/payment-matches.csv` lists PAY-9037 (495.46, reference 'OCT STATEMENT') as unconfirmed, not part of this run's two input files.
- Figures are only as current as `figures.csv`. Any payment, credit or dispute recorded after that file was made must be checked against the ledger before anything is sent (5.2).
