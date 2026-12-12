# Statement pack as at Monday 2 November 2026

For Rosa to check. Nothing has been sent and nobody has been contacted.

| Customer ID | Name | Balance | Overdue | Stage | File name |
| --- | --- | ---: | ---: | --- | --- |
| C001 | Harbourline Hotels Group | 10,211.79 | 10,211.79 | 60 (hold, no letter) | `C001-harbourline-hotels-group.md` |
| C004 | Brickyard Bistro | 1,880.25 | 1,084.06 | None (only overdue invoice is disputed) | `C004-brickyard-bistro.md` |
| C005 | Morning Tide Coffee | 1,539.89 | 202.72 | None (under 7 days) | `C005-morning-tide-coffee.md` |
| C009 | Pocket Espresso Bar | 339.22 | 339.22 | 35 (phone call, no letter) | `C009-pocket-espresso-bar.md` |
| C010 | Riverside Deli | 1,144.43 | 495.46 | 7 (draft) | `C010-riverside-deli.md` |
| C019 | Westgate College Catering | 4,699.53 | 3,978.99 | 7 (draft) | `C019-westgate-college-catering.md` |
| C024 | Maple Court Care Home | 2,417.84 | 1,487.44 | 7 (draft) | `C024-maple-court-care-home.md` |
| C025 | Fig & Honey Patisserie | 1,316.03 | 708.88 | 7 (draft) | `C025-fig-and-honey-patisserie.md` |
| C030 | Seven Bridges Hostel | 341.14 | 341.14 | 7 (draft) | `C030-seven-bridges-hostel.md` |

## Needs a person

### 1. Hold proposal: Harbourline Hotels Group (C001)

- **Proposal:** place the account on hold (policy 4.1). INV-4141 (1,414.76) is 72 days overdue, which is more than 60.
- The balance of 10,211.79 is within the credit limit of 25,000, so the over-limit trigger is not met.
- The Credit Controller proposes the hold and the Finance Manager approves it (4.3).
- The credit limit is above 10,000, so **the Owner is told the same day** (4.3).
- **Question:** should a final notice also be drafted? None has been. INV-4161 (1,115.12, 58 days) is itself in the 45 to 59 day range, and no letter has been drafted for any Harbourline invoice.

### 2. Account status: Harbourline Hotels Group (C001)

The status in `customers.csv` is "Active - under review", not "Active". The policy does not say what this status means or what it changes.

### 3. Phone call: Pocket Espresso Bar (C009), for the Credit Controller

The oldest invoice, INV-4196 (210.07), is 37 days overdue, so this stage is a phone call (5.1). INV-4206 (129.15, 29 days) is also overdue. Total overdue: 339.22.

### 4. Disputed invoice: Brickyard Bistro (C004)

- INV-4199 (1,084.06, 33 days overdue) is in dispute. No reminder has been drafted (5.2, 6.2).
- **Question:** does a disputed invoice count towards a hold? The policy does not say. Neither trigger is met today: 33 days is not more than 60, and the balance of 1,880.25 is within the limit of 6,000.
- The sources do not show when the dispute was raised or logged, so the 2 working day rule (6.1) could not be checked.

### 5. Wording of every draft needs approval

Section 5.2 requires approved templates, and none is among the sources. This applies to all five drafts: C010, C019, C024, C025 and C030.

### 6. Check against the ledger before anything is sent

Section 5.2 requires reminders to be checked against the ledger before sending. No ledger or payment record is among the sources, so this has not been done.

### 7. Statements do not match the policy's definition

Appendix B defines a statement as open invoices, **payments and credits**, with the balance. These statements show open amounts only, as the brief asks, and each one says so. Please confirm this is acceptable.

### Checks with nothing to report

- **Holds:** both triggers were checked for all nine customers in the pack. Only C001 meets one.
- **Customers outside the pack:** none is more than 10 percent over the credit limit. No customer with an open invoice is over the limit at all.
- **Figures and dates:** every `days_overdue` agrees with its due date as at 2 November 2026, and every due date is 30 days after its invoice date (2.1).
- **Exactly 60 days:** no invoice is exactly 60 days overdue. Note that 5.1 says "60" while 4.1 says "more than 60", so the policy wording should be aligned.

## Run record

**Finished:** 11 December 2026, 11:54 UTC.

**Files read:**

- `step-05-overnight-client-job/work/brief.md`
- `AGENTS.md` (for working rules only, not for facts or figures)
- `step-02-three-deliverables/work/claude/figures.csv`
- `copperleaf/customers.csv`
- `copperleaf/policies/credit-and-collections-policy.md`

I also listed the repository's file and folder names without opening any other source, and read back the pack files to check them.

**Checks done:** nine overdue customers, each with one file and one index row; totals recalculated by script from a typed copy of `figures.csv` and compared with the file by eye; no disputed invoice and no invoice under 7 days overdue appears in a reminder.

**Not sure of:**

- **Dates.** This run was on 11 December 2026, but the pack is as at 2 November 2026, as the brief says. Days overdue and stages would differ if worked out today, so check what is still open before using any draft.
- **Reminder wording.** There is no approved template, so the wording is my own. It states no deadline or consequence.
- **Currency.** The sources give none, so amounts have no currency symbol.
- **Harbourline (C001).** I followed the brief and drafted no letter at all, although several of its invoices are in earlier reminder stages. See item 1 under Needs a person.
- Nothing was committed or pushed.

## Run record: scheduled check run

**Finished:** 12 December 2026, 09:36 UTC. This run was scheduled for 11 December 2026, 18:00 UTC, and started late.

**What happened:** the pack and the run record above (11 December, 11:54 UTC) were already here. I checked them instead of rewriting them. I changed no statement, reminder, table row or item under Needs a person; this section is the only addition.

**Files read:**

- `AGENTS.md` (for working rules only, not for facts or figures)
- `step-05-overnight-client-job/work/brief.md`
- `step-02-three-deliverables/work/claude/figures.csv`
- `copperleaf/customers.csv`
- `copperleaf/policies/credit-and-collections-policy.md`
- `index.md` and the nine customer files in this folder

I also listed the repository's file and folder names without opening any other source.

**Checks done:** recalculated by script from a typed copy of the figures and credit limits, then compared with the pack by eye. The same nine customers are overdue, each has one file and one index row, and balance, overdue, disputed and reminder totals and stages agree. Days overdue agree with the due dates, and due dates are 30 days after invoice dates. Only C001 meets a hold trigger. No customer is over its credit limit. No disputed invoice and no invoice under 7 days overdue appears in a reminder. No errors found.

**Not sure of:**

- The points in the run record above and under Needs a person still stand, including whether Harbourline (C001) should also get a final notice.
- The typed copy used for the check could itself contain a typing slip, although it agreed with the pack.
- This run had no command line access to the folder, so I did not check what Git shows as committed or changed. I ran no Git commands.
