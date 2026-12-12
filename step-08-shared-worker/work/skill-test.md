# Skill test: reminder to Westgate College Catering (INV-4224)

## Without the skill

**DRAFT, not sent.** For Ben (Credit Controller) to check and send. Friendly reminder, 15 days overdue as of 2 November 2026.

**To:** accounts@westgatecollegecatering.example.com
**Subject:** Friendly reminder: invoice INV-4224 (3,037.99), due 18 October 2026

Hello,

I hope you are well. This is a friendly reminder that the invoice below is now past its due date and, according to our records, has not been paid.

- Invoice: INV-4224
- Invoice date: 18 September 2026
- Due date: 18 October 2026
- Amount outstanding: 3,037.99
- Days overdue at 2 November 2026: 15

Thank you for your transfer of 2,838.61 on 29 October. Your remittance shows it was for INV-4197 and INV-4256, so INV-4224 is still outstanding.

Could you arrange payment, or let us know the date we can expect it? If you have already paid it, please send us the payment date and amount so we can match it. If you have any question about the invoice, just reply to this email.

Kind regards,
Ben
Credit Controller, Copperleaf Supply

## With the skill

**Result: no draft. Stopped at step 4 (reminder history not verified).**

Request: "Write a reminder to Westgate College Catering for INV-4224." As-of date for this exercise: 2 November 2026. INV-4231 is left out, as instructed.

| Check | Result | Source |
| --- | --- | --- |
| 1. Open and not disputed | INV-4224 is open, 3,037.99, with no dispute found | `step-02-three-deliverables/work/claude/figures.csv`, `copperleaf/invoices.csv` |
| 2. Days overdue | 15 (due 18 October 2026) | `figures.csv` |
| 3. Stage | Friendly reminder (7 to 20 days), Credit Controller | Policy 5.1 |
| 4. Reminder history | **Not verified.** No evidence that the friendly reminder was sent, and it cannot be confirmed either way. Saved drafts that cover INV-4224 (in this file and in the step 5 statement pack) are not proof of sending | Records searched; user's answer |

Nothing was drafted, sent or held. Next step: verify the reminder history (for example, the sent mail to Westgate's accounts team or Ben's record). If the friendly reminder was not sent, draft it. If it was sent, wait for the next stage at 21 days.
