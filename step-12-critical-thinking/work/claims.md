# Claims in the Harbourline draft

First draft, shown in chat on 14 December 2026. Ledger date: 2 November 2026.

"AI re-check" was done by Claude, which also wrote the draft. It is not an independent check. "Checked?" is for Maria's own check.

Files (line numbers count the header as line 1):

- **figures**: `step-02-three-deliverables/work/claude/figures.csv`
- **customers**: `copperleaf/customers.csv`
- **email**: `copperleaf/emails/01-harbourline-payment-delay.md`
- **policy**: `copperleaf/policies/credit-and-collections-policy.md`

| # | Claim | Type | Evidence | Checked? | AI re-check |
| --- | --- | --- | --- | --- | --- |
| 1 | "stop new deliveries on credit, by putting the account on hold" | inference | figures line 2; policy 4.1, 4.2 | | judgment; consistent with the policy |
| 2 | "This needs Rosa's approval." | fact from a file | policy 4.3, 11 | | matches the source |
| 3 | "Harbourline's limit is above 10,000" | fact from a file | customers line 2 (25,000) | | matches the source |
| 4 | "Amira must be told the same day" | fact from a file | policy 4.3, 11 | | matches the source |
| 5 | "On 2 November, INV-4141 (1,414.76) is 72 days overdue." | fact from a file | figures line 2; date from the request | | matches the source |
| 6 | "More than 60 days triggers a hold" | fact from a file | policy 4.1 | | matches the source |
| 7 | "All five open invoices are overdue" | inference | figures lines 2, 3, 4, 8, 16 | | matches the source |
| 8 | "totalling 10,211.79" | inference | sum of figures lines 2, 3, 4, 8, 16 | | matches the source |
| 9 | "The balance is well within the 25,000 limit" | inference | claim 8; customers line 2 | | matches the source |
| 10 | "so age is the only trigger" | inference | claims 5 and 9; policy 4.1 | | matches the source |
| 11 | "On 29 October they blamed a new finance system" | fact from a file (the customer's own statement) | email lines 3, 8 | | matches the source |
| 12 | "expect to pay everything by the end of November" | fact from a file (the customer's own statement) | email line 10 | | matches the source |
| 13 | "or else half in November and half in December" | fact from a file (the customer's own statement) | email line 10 | | matches the source |
| 14 | "They ask for deliveries to continue because their hotels are fully booked." | fact from a file (the customer's own statement) | email line 12 | | matches the source |
| 15 | "This is not yet an agreed written payment plan" | inference | email line 10; policy 4.4; no agreement found in the files read | | judgment; consistent with the policy |
| 16 | "their request doesn't change the policy" | inference | policy 1.3, 10.3 | | judgment; consistent with the policy |
| 17 | "Rosa may lift the hold once the cause is cleared or a written payment plan is agreed" | fact from a file | policy 4.4, 11 | | matches the source |
| 18 | "Paying INV-4141 alone would help only briefly" | inference | figures lines 2, 3; policy 4.1 | | matches the source |
| 19 | "INV-4161 (1,115.12) passes 60 days on 5 November." | inference | figures line 3 (due 5 September, plus 61 days) | | matches the source |
| 20 | "Paying both (2,529.88)" | inference | sum of figures lines 2, 3 | | matches the source |
| 21 | "would clear the trigger until 25 November" | inference | figures line 4; policy 4.1; assumes no other cause | | matches the source |
| 22 | "when INV-4193 passes 60 days" | inference | figures line 4 (due 25 September, plus 61 days) | | matches the source |
| 23 | "Ben proposes the hold to Rosa" | inference | policy 4.3, 11 | | judgment; consistent with the policy |
| 24 | "at the same time, offers Harbourline a written plan with firm dates and amounts for her to consider" | assumption | none found; policy 4.4 does not say who offers a plan or when; policy 5.3 says a person reads and sends every customer message | | NOT SUPPORTED: no file or policy section backs it |
| 25 | "a hold may strain a large customer" | assumption | none for the strain; "large" rests only on customers line 2 | | NOT SUPPORTED: no evidence of any strain |
| 26 | "during its busy season" | assumption | only the customer's own statement, email line 12 | | customer's word only |
| 27 | "continuing on credit increases what Copperleaf could lose" | inference | more credit deliveries add to the balance; no file shows how likely a loss is | | reasonable; size of risk unknown |
