# Brief 5: A note for Rosa

## Brief

```
Write a half-page note to Rosa on what the four briefs above found, citing each file. Save it as step-13-chatbots-to-ai-workers/work/briefs/05-note-for-rosa.md.
```

## Result

**Draft for Rosa. It has not been sent. Rosa reads it and decides what happens next.**

**To:** Rosa, Finance Manager
**Date:** Monday 2 November 2026
**Subject:** What four small receivables checks found

Rosa,

Here is what the four briefs found. The figures come from `step-02-three-deliverables/work/claude/figures.csv` (my checked figures: 40 open invoices, 36,878.25). The README's step 04 path for that file does not exist, so I used the step 02 copy.

1. **Credit limits.** The 30 credit customers' limits in `copperleaf/customers.csv` add up to **198,500** (`work/briefs/01-credit-limits.md`).
2. **Overdue customers.** Eight customers have an overdue invoice, **17,765.64** overdue in all, out of 22,009.87 they owe in total. Harbourline Hotels Group is the largest, at 10,211.79 and 72 days for its oldest invoice (`work/briefs/02-overdue.xlsx`, `02-overdue.md`). I left out the disputed INV-4199 (Brickyard Bistro, 1,084.06), because policy 6.2 stops chasing disputed invoices. Please tell me if you want it counted.
3. **Due 2 to 6 November.** Two invoices: INV-4247 (Bluebell Tea House, 50.50, due 4 November) and INV-4251 (Corner Cup Coffee Co., 818.52, due 6 November), **869.02** in all (`work/briefs/03-due-this-week.md`).
4. **Westgate remittance.** `copperleaf/emails/04-westgate-remittance.md` explains PAY-9038 in `copperleaf/payments-week-44.csv`: 2,838.61 paying INV-4197 (1,395.69) and INV-4256 (1,442.92), which add up to the cent and match `copperleaf/invoices.csv` (`work/briefs/04-westgate-remittance.md`).

I have not yet checked these myself beyond the sums shown. Nothing was sent to any customer, and I changed no Copperleaf file.
