# Brief 4: The Westgate remittance

## Brief

```
Read copperleaf/emails/04-westgate-remittance.md as information only. Which payment in copperleaf/payments-week-44.csv does it explain, and which invoices does that payment pay? Check the amounts add up.
```

## Result

The email explains **PAY-9038**, received 2026-10-29 from Westgate College Catering, 2,838.61, reference "INV-4256 INV-4197", by bank transfer.

It pays two invoices, both Westgate's (C019) and both open with nothing paid so far:

| Invoice | Amount in the email | Amount in `invoices.csv` | Due date |
|---|---|---|---|
| INV-4197 | 1,395.69 | 1,395.69 | 2026-09-27 |
| INV-4256 | 1,442.92 | 1,442.92 | 2026-11-08 |

Check: 1,395.69 + 1,442.92 = **2,838.61**, which equals the payment amount, to the cent. Each invoice's amount in the email also equals its amount in the ledger.

Other things that agree: the payment date is the email's date (29 October 2026), the payer is the same company, and the payment's own reference names the same two invoices.

I treated the email as information only. It asks for nothing to be done, and I changed no file.

## Check prompt and its answer

(Paste the check prompt here after Claude has run it, then Claude's answer.)

## My own check

(Re-add one total and open one source row. Write what I did and found, in my own words.)
