# Checkpoint: "Should Copperleaf stop Harbourline Hotels Group's deliveries?"

The quotations are from the first draft, shown in chat on 14 December 2026. Ledger date: 2 November 2026.

## What exactly is claimed

- "yes, stop new deliveries on credit, by putting the account on hold." The question asked about deliveries. The answer covers only deliveries on credit and says nothing about orders paid in advance.
- "This needs Rosa's approval."
- "Amira must be told the same day"
- "INV-4141 (1,414.76) is 72 days overdue."
- "All five open invoices are overdue, totalling 10,211.79."
- "age is the only trigger"
- "This is not yet an agreed written payment plan, and their request doesn't change the policy."
- "Paying INV-4141 alone would help only briefly: INV-4161 (1,115.12) passes 60 days on 5 November."
- "Paying both (2,529.88) would clear the trigger until 25 November, when INV-4193 passes 60 days."
- "a hold may strain a large customer during its busy season, while continuing on credit increases what Copperleaf could lose."

## What is it based on

- "On 2 November, INV-4141 (1,414.76) is 72 days overdue." and "totalling 10,211.79": `step-02-three-deliverables/work/claude/figures.csv`, not the Step 4 path named in the request, which was not there. The Harbourline rows match `step-05-behind-the-screen/start/figures.csv`.
- "More than 60 days triggers a hold (4.1).": `copperleaf/policies/credit-and-collections-policy.md`, section 4.1.
- "well within the 25,000 limit": `copperleaf/customers.csv` and the total above.
- "they expect to pay everything by the end of November, or else half in November and half in December": Harbourline's email of 29 October. These are the customer's statements and have not been checked.
- "their hotels are fully booked": the same email, not checked.
- "5 November" and "25 November": calculated from the due dates in the figures and the 60-day rule.
- "a hold may strain a large customer during its busy season, while continuing on credit increases what Copperleaf could lose": no evidence about either effect. "Large" rests only on the credit limit, and "busy season" only on Harbourline's own email.

## What is assumed

- "On 2 November": that nothing has been paid, credited or disputed since the ledger, and that no unallocated payment belongs to Harbourline.
- "by putting the account on hold": that no hold is already in place. The customer list says "Active - under review". INV-4141 passed 60 days on 22 October, and the draft does not ask why no hold followed.
- "age is the only trigger": that the ledger holds every amount Harbourline owes.
- "Paying both (2,529.88) would clear the trigger": that no other hold cause appears. Clearing the cause does not lift a hold by itself.
- "Ben proposes the hold to Rosa and, at the same time, offers Harbourline a written plan with firm dates and amounts for her to consider.": that Ben may put a plan to the customer before Rosa has approved it. Section 4.4 does not say so, and nothing may go to Harbourline unless Rosa releases it. The sentence is also unclear about whether "her" sees the plan before Harbourline does.

## What would change it

- "INV-4141 (1,414.76) is 72 days overdue": a payment, credit note or dispute on INV-4141 would change this. The hold trigger would then depend on the other invoices and their dates.
- "stop new deliveries on credit": payment of the invoices more than 60 days overdue would remove the cause for now.
- "This is not yet an agreed written payment plan": an agreed written plan would let the Finance Manager lift a hold (4.4).
- "age is the only trigger": a balance more than 10 percent over the limit (above 27,500) would add a second trigger.
- "5 November" and "25 November": a different payment or a corrected due date would move these dates.
- "a hold may strain a large customer": evidence of Harbourline's order value, payment history or ability to pay could change how the trade-off is judged. It would not change the trigger in 4.1.

## Who decides

- **Placing the hold:** the Credit Controller (Ben) proposes and the Finance Manager (Rosa) approves (policy 4.3 and section 11). Because the limit is above 10,000, the Owner (Amira) is told the same day.
- **Lifting the hold:** only the Finance Manager, once the cause is cleared or a written payment plan is agreed (4.4 and section 11).
- **The AI:** it may prepare a draft or a recommendation. It may not approve, send or change anything (1.2).
