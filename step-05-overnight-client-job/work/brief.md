# Brief: Copperleaf statements and draft reminders as at Monday 2 November 2026

## Outcome
For every customer with an invoice past its due date on Monday 2 November 2026: a statement of the account and, where section 5.1 of the policy calls for a written reminder, one draft reminder for the highest stage reached. Rosa, the Finance Manager, will check them in the morning. Nothing is sent.

## Sources
- `step-02-three-deliverables/work/claude/figures.csv`: open invoices and days overdue (already counted to 2 November 2026)
- `copperleaf/customers.csv`: customer names, credit limits and account status
- `copperleaf/policies/credit-and-collections-policy.md`: the rules

Use no other source for facts or figures. If a source is missing or unreadable, stop and say so.

## Who is in the pack
Every customer with at least one invoice where `days_overdue` is 1 or more. This includes a customer whose only overdue invoice is disputed. Nobody else.

## Statement
- Dated 2 November 2026.
- Every open invoice for the customer, due or not: invoice number, invoice date, due date, open amount, days overdue (or "not yet due").
- Mark a disputed invoice (`age_band` is `disputed`) "in dispute".
- Totals: **balance** (all open invoices, including disputed ones), **overdue** (those 1 or more days past due, including disputed ones) and **in dispute**.
- Say that the amounts are what remains open, and that payments and credits are not listed separately.

## Reminder stage (policy 5.1)
Take the oldest overdue invoice that is not disputed.

| Days overdue | Stage | What to produce |
| --- | --- | --- |
| Under 7 | None | Statement only |
| 7 to 20 | 7 | Friendly reminder, from the Credit Controller |
| 21 to 34 | 21 | Second reminder, from the Credit Controller, referring to the statement above it |
| 35 to 44 | 35 | No letter: this stage is a phone call. List under "Needs a person" for the Credit Controller |
| 45 to 59 | 45 | Final notice, with a signature line for the Finance Manager (5.1, 11) |
| Over 60 | 60 | No letter: this stage is a hold. List a hold proposal under "Needs a person" |
| Exactly 60 | Unclear | 5.1 says 60, section 4.1 says more than 60. List under "Needs a person" |

If no invoice that is not disputed is overdue, there is no reminder.

## Draft reminder
- Below the statement, headed **DRAFT, NOT SENT**.
- Directly under the heading, one line giving the stage and section, for example "Stage: 21 days, policy section 5.1".
- Addressed to "Accounts team, <customer name>". No contact names, email addresses, phone numbers or bank details (10.1, 10.2).
- List only invoices that are 7 or more days overdue and not disputed (6.2), with their total.
- Sign with the role only, with no personal name.
- Plain and polite. State no fee, interest, deadline, hold or other consequence that the policy does not give.

## Holds (4.1, 4.3)
Propose a hold if an invoice is more than 60 days overdue, or the balance is more than 10 percent over the credit limit. Check both for every customer in the pack. A hold is proposed by the Credit Controller and approved by the Finance Manager. Where the credit limit is above 10,000, say that the Owner is told the same day. Put proposals only in `index.md`, never in a customer's file.

## Files
All in `step-05-overnight-client-job/work/statement-pack/`.

- One file per customer, named `<customer_id>-<short-name>.md`. The short name is the customer name in lower case, with "&" as "and", accents and punctuation removed, and hyphens for spaces. Statement first, reminder (if any) below.
- `index.md`: a table with customer ID, name, balance, overdue, stage and file name, followed by a section headed **Needs a person**.

## Needs a person
Do not guess. List anything that does not fit the policy, including:
- 35-day calls, 60-day cases and hold proposals. For a 60-day case, ask whether a final notice should also be drafted.
- Section 5.2 requires approved templates. None is among the sources, so say the wording of every draft needs approval.
- Any account status other than "Active".
- Any disputed invoice, including whether it counts towards a hold.
- Any figure or date in the sources that does not agree with another.
- Any customer outside the pack who is more than 10 percent over the credit limit.

## Limits
- Draft only. Send nothing and contact nobody (5.3).
- Create or change files only in `step-05-overnight-client-job/work/statement-pack/`.

## Before finishing
Check that every overdue customer has one file and one row in the index, that each total matches `figures.csv`, and that no disputed invoice or invoice under 7 days overdue appears in a reminder.
