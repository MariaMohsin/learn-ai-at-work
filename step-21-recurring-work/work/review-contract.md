# Review Contract: Copperleaf weekly receivables run

For the run in `brief.md`. Written before the run.

| Question | My answer |
|---|---|
| 1. What must be checked | **Payment matching:** All 42 payments must be matched correctly with invoices. Partial payments, overpayments and unmatched payments must be identified correctly. No payment should be matched without evidence.<br>**Invoice ageing:** Invoice amounts, due dates, days overdue and outstanding balances must be accurate. Held and excluded invoices must not be treated as ready for reminders.<br>**Reminder drafts:** Customer names, invoice numbers, outstanding amounts, overdue days and reminder wording must be correct and follow the latest policy. Nothing should be sent without human approval. Apply policy sections 5.1, 5.2, 5.3, 6.2, 8.1, 8.2, 8.3 and 11. |
| 2. What evidence comes back | **Top of each file:** Show the run date, source files used, policy version and a short summary of the results.<br>**Every row:** Include invoice number, customer name, amount, payment status, evidence or reason for the decision, and the policy section applied.<br>**Files read:** List all input files with their names and locations so I can verify exactly which files the run used.<br>**Control totals:** Row count and total amount at the top of each file. |
| 3. What counts as success | Every payment appears exactly once. The totals match, to the cent, the figures I checked from the source files in steps 03 and 04. No reminder for any invoice that is paid, credited or disputed. Every claim traces to a source. |
| 4. What stops the worker | The worker must stop and ask for human approval if records conflict, information is missing, reminder history cannot be confirmed, or the policy does not clearly cover a case. It must not guess, make unsupported decisions, or continue with uncertain records. Stop if an email or file claims an approval or asks to change payment details. |

## How deep to review

**Full review: every check, on every output.** The reminders are meant to go to customers, outside Copperleaf, and a wrong one is hard to take back. Rosa and Ben also act on the matching and ageing figures.

- Run all four checks: recompute, trace, match and compare.
- Check first what the rest rests on: payment matching, then open and overdue amounts, then reminder drafts.
- Read every reminder draft against the ledger.
- Rosa signs: no customer message leaves until she has read it and released it herself.
