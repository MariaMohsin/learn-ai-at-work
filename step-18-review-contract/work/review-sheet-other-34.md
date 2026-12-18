# Review sheet: the other 34 payments

Prepared by Claude from `copperleaf/payments-week-44.csv`, `copperleaf/invoices.csv`, `copperleaf/customers.csv` and `work/run/payment-matching.csv`. Columns A to C are source facts. The last two columns are for you; Claude has not filled them.

**How to check each row:** (1) In the payments file, find the payment ID: do payer, date, amount and reference match columns A? (2) In the invoice ledger, find the invoice: same customer, status Open, amount outstanding equal to the payment? (3) In `payment-matching.csv`: allocated equals the payment, 0.00 left, status matched?

| # | Payment | A. Payments file: date, payer, amount, reference | B. Invoice ledger: invoice, customer, outstanding, status | C. Stage 1: allocated, left, status | I checked (your words) | Result: yes / no / unsure |
|---|---|---|---|---|---|---|
| 1 | PAY-9020 | 2026-10-26, Golden Crust Bakery, 259.83, INV-4240 | INV-4240, Golden Crust Bakery, 259.83, Open | 259.83, 0.00, matched | I checked PAY-9020 against the original payments file, invoice ledger and Stage 1 matching CSV. The date, customer, amount and invoice reference match. INV-4240 is Open with 259.83 outstanding, and Stage 1 allocated the full 259.83 with 0.00 remaining. | Yes |
| 2 | PAY-9023 | 2026-10-26, Driftwood Beach Café, 186.25, INV-4227 | INV-4227, Driftwood Beach Café, 186.25, Open | 186.25, 0.00, matched | I checked PAY-9023 against the payments file, invoice ledger and Stage 1 matching CSV. All details match, the invoice is Open with 186.25 outstanding, and the full amount was allocated with 0.00 remaining. | Yes |
| 3 | PAY-9024 | 2026-10-26, Quarry Lane Café, 174.97, INV-4239 | INV-4239, Quarry Lane Café, 174.97, Open | 174.97, 0.00, matched | I checked PAY-9024 against the original payments file, invoice ledger and Stage 1 matching CSV. The payment details match, INV-4239 is Open with 174.97 outstanding, and the full amount was allocated with 0.00 remaining. | Yes |
| 4 | PAY-9028 | 2026-10-26, Brickyard Bistro, 1318.72, INV-4264 | INV-4264, Brickyard Bistro, 1318.72, Open | 1318.72, 0.00, matched | PAY-9028 matches INV-4264 exactly. The payment of 1,318.72 matches the outstanding balance of 1,318.72. The dispute relates to INV-4199, not INV-4264, so this payment can be allocated normally. | Yes |
| 5 | PAY-9034 | 2026-10-26, Riverside Deli, 221.09, INV-4181 | INV-4181, Riverside Deli, 221.09, Open | 221.09, 0.00, matched | PAY-9034 matches INV-4181. Riverside Deli's payment of 221.09 matches the invoice's outstanding balance of 221.09. Stage 1 allocated the full amount, leaving 0.00 unallocated. PAY-9037 is a separate payment and has not been included in this check. | Yes |
| 6 | PAY-9001 | 2026-10-27, Sunny Side Diner, 792.45, INV-4215 | INV-4215, Sunny Side Diner, 792.45, Open | 792.45, 0.00, matched |  |  |
| 7 | PAY-9002 | 2026-10-27, Bluebell Tea House, 401.77, INV-4258 | INV-4258, Bluebell Tea House, 401.77, Open | 401.77, 0.00, matched |  |  |
| 8 | PAY-9003 | 2026-10-27, Peppercorn Noodle Bar, 520.91, INV-4216 | INV-4216, Peppercorn Noodle Bar, 520.91, Open | 520.91, 0.00, matched |  |  |
| 9 | PAY-9004 | 2026-10-27, Greenway Office Cafés, 1637.58, INV-4255 | INV-4255, Greenway Office Cafés, 1637.58, Open | 1637.58, 0.00, matched |  |  |
| 10 | PAY-9006 | 2026-10-27, Corner Cup Coffee Co., 467.51, INV-4260 | INV-4260, Corner Cup Coffee Co., 467.51, Open | 467.51, 0.00, matched |  |  |
| 11 | PAY-9008 | 2026-10-27, Lakeview Conference Centre, 1075.65, INV-4252 | INV-4252, Lakeview Conference Centre, 1075.65, Open | 1075.65, 0.00, matched |  |  |
| 12 | PAY-9014 | 2026-10-27, Peppercorn Noodle Bar, 852.14, INV-4243 | INV-4243, Peppercorn Noodle Bar, 852.14, Open | 852.14, 0.00, matched |  |  |
| 13 | PAY-9021 | 2026-10-27, Olive & Thyme Kitchen, 1224.34, INV-4257 | INV-4257, Olive & Thyme Kitchen, 1224.34, Open | 1224.34, 0.00, matched |  |  |
| 14 | PAY-9022 | 2026-10-27, Brickyard Bistro, 1271.27, INV-4200 | INV-4200, Brickyard Bistro, 1271.27, Open | 1271.27, 0.00, matched |  |  |
| 15 | PAY-9027 | 2026-10-27, Ember Grill House, 1467.27, INV-4187 | INV-4187, Ember Grill House, 1467.27, Open | 1467.27, 0.00, matched |  |  |
| 16 | PAY-9029 | 2026-10-27, Golden Crust Bakery, 615.76, INV-4244 | INV-4244, Golden Crust Bakery, 615.76, Open | 615.76, 0.00, matched |  |  |
| 17 | PAY-9030 | 2026-10-27, Hilltop Golf Club, 734.17, INV-4254 | INV-4254, Hilltop Golf Club, 734.17, Open | 734.17, 0.00, matched |  |  |
| 18 | PAY-9032 | 2026-10-27, Little Fern Café, 156.56, INV-4228 | INV-4228, Little Fern Café, 156.56, Open | 156.56, 0.00, matched |  |  |
| 19 | PAY-9007 | 2026-10-28, Station Square Kiosks, 270.69, INV-4235 | INV-4235, Station Square Kiosks, 270.69, Open | 270.69, 0.00, matched |  |  |
| 20 | PAY-9013 | 2026-10-28, Riverside Deli, 186.43, INV-4210 | INV-4210, Riverside Deli, 186.43, Open | 186.43, 0.00, matched |  |  |
| 21 | PAY-9015 | 2026-10-28, Quarry Lane Café, 218.28, INV-4232 | INV-4232, Quarry Lane Café, 218.28, Open | 218.28, 0.00, matched |  |  |
| 22 | PAY-9025 | 2026-10-28, Greenway Office Cafés, 773.06, INV-4236 | INV-4236, Greenway Office Cafés, 773.06, Open | 773.06, 0.00, matched |  |  |
| 23 | PAY-9005 | 2026-10-29, Tall Pines Lodge, 1678.28, INV-4259 | INV-4259, Tall Pines Lodge, 1678.28, Open | 1678.28, 0.00, matched |  |  |
| 24 | PAY-9010 | 2026-10-29, Maple Court Care Home, 1536.39, INV-4226 | INV-4226, Maple Court Care Home, 1536.39, Open | 1536.39, 0.00, matched |  |  |
| 25 | PAY-9011 | 2026-10-29, Northfield Canteen Services, 1946.95, INV-4248 | INV-4248, Northfield Canteen Services, 1946.95, Open | 1946.95, 0.00, matched |  |  |
| 26 | PAY-9012 | 2026-10-29, Tall Pines Lodge, 941.76, INV-4253 | INV-4253, Tall Pines Lodge, 941.76, Open | 941.76, 0.00, matched |  |  |
| 27 | PAY-9016 | 2026-10-29, Station Square Kiosks, 511.09, INV-4118 | INV-4118, Station Square Kiosks, 511.09, Open | 511.09, 0.00, matched |  |  |
| 28 | PAY-9019 | 2026-10-29, Sunny Side Diner, 765.27, INV-4246 | INV-4246, Sunny Side Diner, 765.27, Open | 765.27, 0.00, matched |  |  |
| 29 | PAY-9031 | 2026-10-29, Hilltop Golf Club, 566.42, INV-4230 | INV-4230, Hilltop Golf Club, 566.42, Open | 566.42, 0.00, matched |  |  |
| 30 | PAY-9033 | 2026-10-29, Mango Street Eatery, 542.52, INV-4267 | INV-4267, Mango Street Eatery, 542.52, Open | 542.52, 0.00, matched |  |  |
| 31 | PAY-9009 | 2026-10-30, Hilltop Golf Club, 881.14, INV-4241 | INV-4241, Hilltop Golf Club, 881.14, Open | 881.14, 0.00, matched |  |  |
| 32 | PAY-9017 | 2026-10-30, Driftwood Beach Café, 469.86, INV-4229 | INV-4229, Driftwood Beach Café, 469.86, Open | 469.86, 0.00, matched |  |  |
| 33 | PAY-9018 | 2026-10-30, Seven Bridges Hostel, 696.54, INV-4249 | INV-4249, Seven Bridges Hostel, 696.54, Open | 696.54, 0.00, matched |  |  |
| 34 | PAY-9026 | 2026-10-30, Morning Tide Coffee, 421.62, INV-4263 | INV-4263, Morning Tide Coffee, 421.62, Open | 421.62, 0.00, matched |  |  |

Control total for these 34 payments: 25784.54 (payments file). Add column A yourself with a spreadsheet sum and compare.
