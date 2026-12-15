# Job 1: payments received in week 44, matched to invoices

DRAFT for your review. As of Monday 2 November 2026. Policy version 4.0, section 8. Nothing has been applied to any Copperleaf file: this list is a proposal.

**Rule used (Role Contract 8.1):** a payment is matched only when the payer, the invoice reference and the amount all match exactly. Anything else is listed as unallocated with the reason, and never applied by guesswork.

## Totals

| | Payments | Amount |
|---|---|---|
| All payments in `payments-week-44.csv` | 42 | 31,367.91 |
| Matched (exact) | 35 | 28,623.15 |
| Unallocated / not applied | 7 | 2,744.76 |
| Check: matched + unallocated | 42 | 31,367.91 |

The 35 matched payments cover 36 invoices, because PAY-9038 pays two.

## Matched payments (35)

Each row: the payer's name agrees with the invoice's customer in `customers.csv`, the reference is an invoice in `invoices.csv`, and the amount equals the invoice amount. Each invoice is "Open" with 0.00 paid in `invoices.csv`, so none was already applied.

| Payment | Payer | Invoice | Amount |
|---|---|---|---|
| PAY-9020 | Golden Crust Bakery | INV-4240 | 259.83 |
| PAY-9023 | Driftwood Beach Café | INV-4227 | 186.25 |
| PAY-9024 | Quarry Lane Café | INV-4239 | 174.97 |
| PAY-9028 | Brickyard Bistro | INV-4264 | 1,318.72 |
| PAY-9034 | Riverside Deli | INV-4181 | 221.09 |
| PAY-9001 | Sunny Side Diner | INV-4215 | 792.45 |
| PAY-9002 | Bluebell Tea House | INV-4258 | 401.77 |
| PAY-9003 | Peppercorn Noodle Bar | INV-4216 | 520.91 |
| PAY-9004 | Greenway Office Cafés | INV-4255 | 1,637.58 |
| PAY-9006 | Corner Cup Coffee Co. | INV-4260 | 467.51 |
| PAY-9008 | Lakeview Conference Centre | INV-4252 | 1,075.65 |
| PAY-9014 | Peppercorn Noodle Bar | INV-4243 | 852.14 |
| PAY-9021 | Olive & Thyme Kitchen | INV-4257 | 1,224.34 |
| PAY-9022 | Brickyard Bistro | INV-4200 | 1,271.27 |
| PAY-9027 | Ember Grill House | INV-4187 | 1,467.27 |
| PAY-9029 | Golden Crust Bakery | INV-4244 | 615.76 |
| PAY-9030 | Hilltop Golf Club | INV-4254 | 734.17 |
| PAY-9032 | Little Fern Café | INV-4228 | 156.56 |
| PAY-9007 | Station Square Kiosks | INV-4235 | 270.69 |
| PAY-9013 | Riverside Deli | INV-4210 | 186.43 |
| PAY-9015 | Quarry Lane Café | INV-4232 | 218.28 |
| PAY-9025 | Greenway Office Cafés | INV-4236 | 773.06 |
| PAY-9005 | Tall Pines Lodge | INV-4259 | 1,678.28 |
| PAY-9010 | Maple Court Care Home | INV-4226 | 1,536.39 |
| PAY-9011 | Northfield Canteen Services | INV-4248 | 1,946.95 |
| PAY-9012 | Tall Pines Lodge | INV-4253 | 941.76 |
| PAY-9016 | Station Square Kiosks | INV-4118 | 511.09 |
| PAY-9019 | Sunny Side Diner | INV-4246 | 765.27 |
| PAY-9031 | Hilltop Golf Club | INV-4230 | 566.42 |
| PAY-9033 | Mango Street Eatery | INV-4267 | 542.52 |
| PAY-9038 | Westgate College Catering | INV-4256 and INV-4197 | 2,838.61 (1,442.92 + 1,395.69) |
| PAY-9009 | Hilltop Golf Club | INV-4241 | 881.14 |
| PAY-9017 | Driftwood Beach Café | INV-4229 | 469.86 |
| PAY-9018 | Seven Bridges Hostel | INV-4249 | 696.54 |
| PAY-9026 | Morning Tide Coffee | INV-4263 | 421.62 |

Notes on matched rows:
- **PAY-9038** is one payment for two invoices. Both references are in the payment record, and the two invoice amounts add to the payment exactly (1,442.92 + 1,395.69 = 2,838.61).
- **PAY-9016** pays INV-4118, the oldest open invoice in the file (due 9 August 2026).
- **PAY-9022** pays INV-4200. Brickyard Bistro's other invoice, INV-4199, is disputed and is not touched.

## Unallocated or not applied (7)

| Payment | Payer | Amount | Reference | Why it is not applied | A person needs to decide |
|---|---|---|---|---|---|
| PAY-9039 | Sunny Side Diner | 792.45 | INV-4215 | Duplicate of PAY-9001, same payer, reference and amount, received 3 days later. INV-4215 is already matched. | Is it a second payment to refund or credit? |
| PAY-9040 | Quarry Lane Café | 152.91 | INV-4122 | INV-4122 is already "Paid" in `invoices.csv` with 152.91 paid. | Is this payment the one already recorded, or a second payment? |
| PAY-9035 | Bluebell Tea House | 50.49 | INV-4247 | Part payment: INV-4247 is 100.99, so the amount does not match exactly. | Apply as a part payment, leaving 50.50 open? |
| PAY-9036 | Station Square Kiosks | 401.05 | INV-4242 | Overpayment: INV-4242 is 281.05, so 120.00 is more than the invoice (policy 8.1). | Apply 281.05 and keep 120.00 unallocated? Email 03 asks for a refund: see job 5. |
| PAY-9037 | Riverside Deli | 495.46 | "OCT STATEMENT" | No invoice reference. The amount equals INV-4220 (495.46, open), but the reference doesn't name it. | Confirm it belongs to INV-4220? I have not assumed it. |
| PAY-9041 | KESTREL EVENTS LTD | 640.00 | "KESTREL 2211" | The payer is not a customer in `customers.csv`, and no invoice has that reference. | Who is it, and what is it for? Policy 8.2: contact within 5 working days. |
| PAY-9042 | Little Fern Café | 212.40 | INV-9999 | INV-9999 is not an invoice in `invoices.csv`. | Which invoice was meant? |

Unallocated total: 792.45 + 152.91 + 50.49 + 401.05 + 495.46 + 640.00 + 212.40 = 2,744.76.

## Differences from your step 04 `figures.csv`

`figures.csv` appears to have been built with some of these payments treated differently (for example, INV-4247 shows 50.50 open and INV-4242 is not listed). Job 2 should reconcile that after you decide the rows above.
