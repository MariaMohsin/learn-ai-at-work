
# Step 02: My checks

## Rosa's decisions

### Applied

- PAY-9035 (Bluebell Tea House): apply 50.49 to INV-4247.
  Still open: 100.99 - 50.49 = 50.50
  Why: This is a part payment, so the remaining balance stays open.

- PAY-9036 (Station Square Kiosks): apply 281.05 to INV-4242.
  Held as unallocated: 401.05 - 281.05 = 120.00
  Why: The invoice is fully paid. The extra amount must remain unallocated. The refund request to a new bank account needs verification.

- PAY-9038 (Westgate College Catering): apply to INV-4197 and INV-4256.
  Check: 1395.69 + 1442.92 = 2838.61
  Why: The remittance email provides the split for the two invoices.

### Held

- PAY-9037 (Riverside Deli): hold 495.46 as unallocated.
  Why: The payment reference only says OCT STATEMENT. Although the amount matches INV-4220, the customer has not confirmed which invoice it pays.
  Next step: Ben must contact Riverside Deli within 5 working days to confirm the payment allocation.

- PAY-9039 (Sunny Side Diner): hold 792.45 as unallocated.
  Why: PAY-9001 has already settled INV-4215, and PAY-9019 covered INV-4246. PAY-9039 appears to be a duplicate payment, so it must not be applied again without confirmation.
  Next step: Ben must contact Sunny Side Diner within 5 working days to clarify the duplicate payment. Any refund must follow policy 8.3.

- PAY-9040 (Quarry Lane Café): Unallocated — reference INV-4122 points to an  invoice already marked as fully paid.
  Why: The payment amount is 152.91, matching the fully paid INV-4122. Other open Quarry Lane invoices are either already matched to other payments or have different amounts. No supporting email evidence is available.
  Next step: Credit Controller to contact Quarry Lane Café within 5 working days of receipt (by 2 November 2026), confirm whether this is a duplicate payment or an incorrect reference, and keep the payment unallocated until clarified. If confirmed as an overpayment, obtain Finance Manager approval before refunding to the account on file.

- PAY-9041 (KESTREL EVENTS LTD): Hold 640.00 as unallocated.
  Why: "KESTREL 2211" is not a valid invoice reference. Kestrel does not appear in the customer or invoice records, no invoice matches the payment amount, and no supporting email evidence is available. The sender and purpose of the payment are unknown.
  Next step: Credit Controller to trace and identify the sender, possibly through the bank, then contact the identified sender within 5 working days to establish the payment purpose. Keep the payment unallocated until verified.

- PAY-9042 (Little Fern Café): Hold 212.40 as unallocated.
  Why: Reference INV-9999 does not match any invoice on the ledger. No supporting email evidence is available, so the payment purpose cannot be confirmed.
  Next step: Ben to contact Little Fern Café by 5 November 2026 to establish what the payment relates to. Keep the payment unallocated until verified, in line with policies 8.1 and 8.2.


## Checks

### 1. Grand total
- My sum of figures.csv (F2:F41): 36878.25
- Sheet grand total (Summary B10): 36878.25
- Do they match? Yes

Checks 2 to 11 below were run by Claude at my request on 10 December 2026. I did not work them out by hand.

### 2. Age-band totals
- 1-30: sum of amount_open in figures.csv (11 rows) 12,441.91 / sheet B5 12,441.91 / match: Yes
- 31-60: sum of amount_open in figures.csv (3 rows) 3,908.97 / sheet B6 3,908.97 / match: Yes

### 3. Days overdue (2 November 2026 minus due date)
- INV-4247: due 2026-11-04, -2 days, not yet due. Matches figures.csv.
- INV-4220: due 2026-10-16, 17 days, 1-30. Matches figures.csv.
- INV-4141: due 2026-08-22, 72 days, 61-90. Matches figures.csv.

### 4. Matched payments applied
- INV-4240 (paid by PAY-9020, 259.83): not listed as open.
- INV-4227 (paid by PAY-9023, 186.25): not listed as open.

### 5. Disputed invoice
- INV-4199, 1,084.06, 33 days past due: on its own "disputed" line, not counted in any age band.

### 6. Sheet formulas
- Summary B4 to B10 are formulas, not typed numbers.

### 7. Test row (live sheet)
- Added in Invoices row 42: amount 1,000.00, due 2026-12-02, not yet due.
- Not-yet-due total went from 18,028.55 to 19,028.55. Grand total went from 36,878.25 to 37,878.25.
- Row removed. Both totals returned to 18,028.55 and 36,878.25.

### 8. All three agree, no rounding
- Total owed 36,878.25 and overdue 17,765.64 (excluding disputed) are the same in the sheet, memo and slides.
- Slides show exact amounts.

### 9. Copies match
- aged-receivables.xlsx, overdue-memo.docx and monday-slides.pptx show total owed 36,878.25.
- The copies were rebuilt from the artifacts' contents, not made with Export.
- Must be saved again after any further memo or slide edit.

### 10. Policy claims in the memo
- Checked against sections 4.1 to 4.4, 5.1 to 5.3, 6.2 and 6.3: they agree.
- Open point: the memo assumes Harbourline is not already on hold. Not confirmed.

### 11. Privacy
- Sheet, memo and slides are readable by the owner only.
