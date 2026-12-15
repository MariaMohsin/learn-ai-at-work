# Job 1 record: matching week 44 payments

**Files read:** `copperleaf/payments-week-44.csv`, `copperleaf/invoices.csv`, `copperleaf/customers.csv` (to map each invoice's customer_id to a customer name), `copperleaf/policies/credit-and-collections-policy.md` section 8 (read earlier in this session, version 4.0), and the four emails (read for job 5; the Westgate remittance and the Station Square request relate to PAY-9038 and PAY-9036). I did not read `copperleaf/archive/`.

**Steps:**
1. Listed all 42 payments.
2. For each, looked up the referenced invoice in `invoices.csv`, took its customer_id, and compared the customer's name with the payer, and the invoice amount with the payment.
3. Matched when payer, reference and amount were all exact, and the invoice was Open with nothing paid.
4. Put every other payment in the unallocated list with its reason.
5. Totalled the file, the matched payments and the unallocated payments by script: 42 payments, 31,367.91; 35 matched, 28,623.15; 7 unallocated, 2,744.76. 28,623.15 + 2,744.76 = 31,367.91. The two invoices of PAY-9038 add to 2,838.61.

**Not sure about:**
- PAY-9035, a part payment. The matching rule only applies exact matches, so I did not apply it. Your step 04 `figures.csv` appears to treat it as applied (INV-4247 shows 50.50).
- PAY-9040. INV-4122 is already Paid, but I can't tell whether this payment is the one already recorded.
- PAY-9037. The amount equals INV-4220, but the reference does not name it, so I did not assume.
- PAY-9036. Policy 8.1 says a payment that is more than the invoice is recorded as unallocated, so I did not apply even the 281.05.

**Stopped for:** the seven unallocated payments, each for a person to decide. Nothing was applied to any file and nothing was sent.
