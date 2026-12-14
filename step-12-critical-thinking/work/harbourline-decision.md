# Harbourline Hotels Group (C001): credit hold decision

**For:** Rosa (Finance Manager) and Amira (Owner). **Ledger date:** 2 November 2026.

> **Draft, not ready to rely on:** none of the facts below is yet marked as checked in `claims.md`. Numbers in [brackets] are its rows.

## Decision and who makes it

Should Harbourline be put on credit hold? Ben proposes and **Rosa approves**; because the limit is above 10,000, Amira is told the same day (policy 4.3, 11). Not yet approved.

## Facts

Sources: **figures** = `step-02-three-deliverables/work/claude/figures.csv`; **customers** = `copperleaf/customers.csv`; **email** = `copperleaf/emails/01-harbourline-payment-delay.md`; **policy** = `copperleaf/policies/credit-and-collections-policy.md`.

- INV-4141 (1,414.76) is 72 days overdue. [5; figures]
- Five open invoices, all overdue, total 10,211.79. [7, 8; figures]
- The credit limit is 25,000, so age is the only hold trigger. [3, 9, 10; customers, figures, policy 4.1]
- INV-4161 (1,115.12) passes 60 days on 5 November, and INV-4193 on 25 November. [19, 22; figures, policy 4.1]
- On 29 October Harbourline said a new finance system had held payments. It expects to pay by the end of November, or proposes half in November and half in December. It asks for deliveries to continue. [11–14; email, the customer's own statements]

## Options

| Option | What the policy says |
| --- | --- |
| **A. Hold now** | Required: over 60 days places the account on hold (4.1). No new orders on credit (4.2). |
| **B. Hold, with a route to lift it** | Allowed: Rosa may lift it once the cause is cleared or a written payment plan is agreed (4.4). |
| **C. Keep delivering on credit** | Not allowed for an account on hold (4.2). Skipping the hold would depart from 4.1. |

## Recommendation

**B: hold now, and set out how it can be lifted.** INV-4141 is past the limit, and the email is not an agreed written plan [15]. A route to lifting it gives Harbourline a reason to commit to dates. **This follows the policy.**

- Paying INV-4141 and INV-4161 (2,529.88) would clear the cause until 25 November [20, 21]. Paying INV-4141 alone would do so only until 5 November [18].
- Rosa may consider paid-in-advance deliveries. Policy 4.2 bars only credit; it does not expressly address this case.
- Nothing goes to Harbourline unless Rosa releases it.

## Assumptions

- **Assumption:** nothing has been paid, credited or disputed since the ledger date, and no unallocated payment is Harbourline's.
- **Assumption:** no hold is already in place.
- **Assumption:** a hold may strain the relationship during Harbourline's busy season. There is no evidence of the effect. [25, 26]

## What would change it

- INV-4141 and any other invoice over 60 days being paid, credited or disputed before approval.
- A written payment plan agreed before approval. Rosa would then decide whether a hold is still needed; the policy does not say.
- A correction to the ledger or a due date.

## Objections considered

| Objection | Answer |
| --- | --- |
| Only about 14% of the balance is over 60 days. | The trigger is any one invoice (4.1). |
| The balance is well within the limit. | Age and limit are separate triggers (4.1). |
| The delay has a plausible reason. | It is unverified, and 4.1 makes no exception. It may support a plan. |
| A hold could slow payment or lose the customer. | Possible; no evidence either way. Option B and payment in advance may reduce the risk. |
| "Stop deliveries" goes further than the policy. | Agreed: the hold stops credit deliveries only. |

**Still to confirm:** whether any Harbourline orders are now being delivered.
