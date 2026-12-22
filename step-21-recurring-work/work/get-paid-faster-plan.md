# How could Copperleaf get paid faster?

DRAFT for Amira. Written 22 December 2026 for step 21, following lesson 9.7 of The AI Agent Factory. Figures are as of Monday 2 November 2026 and come from Copperleaf's files. The files don't state a currency, so none is shown. Policy references are to version 4.0.

## The decision for Amira

Approve, change or refuse these three actions. They aim to cut late payment where the files show it: half of what is open is overdue, over half of that is one customer, and more than two in five payments in the week I could measure arrived after the due date.

| # | Action | Owner | When (days after Amira decides) | Cost | Risk | How we will know it worked |
|---|---|---|---|---|---|---|
| 1 | Add a friendly reminder 3 to 5 days before each invoice is due, to every customer. Policy 5.1 starts chasing only at 7 days overdue, so Rosa proposes the change and Amira approves it. The worker drafts, Rosa reads and releases every message (5.3) | Rosa | Decide in 7 days. Start 14 days later | Rosa's reading time. Not measured yet | More messages for Rosa to read. A reminder to a customer who has paid or disputed the invoice (5.2, 6.2) | Share of payments received on or before the due date. Baseline: 22 of 39 (56%) in week 44. Review after 4 weeks of reminders |
| 2 | Meet Harbourline Hotels Group and agree a written payment plan for its 5 overdue invoices (10,211.79). Its INV-4141 is 72 days overdue, so the account meets the hold rule (4.1). If no plan is agreed, Ben proposes a hold and Rosa decides (4.3) | Rosa, with Ben | Within 14 days | A hold stops its credit orders, so there is a revenue cost. Not measured | Losing the customer. A plan that isn't kept | Harbourline's overdue total, shown in each Monday report. Baseline 10,211.79. INV-4141 paid or covered by a written plan within 14 days |
| 3 | Test an early payment discount of 2% for payment within 10 days, with 2 or 3 customers other than Harbourline, for one month. The Owner must approve different terms in writing (2.4) | Amira decides, Rosa runs | Decide in 14 days. Run for 30 days | 2% of each invoice that takes it, which is 20 per 1,000 paid | Customers take the discount but would have paid on time anyway. Effect on margin: not known | Days from invoice date to payment for those customers, against their last 3 invoices in the files |

## What could not be verified (not known)

- **Why customers pay late.** The files show when, not why.
- **Whether a reminder before the due date works at Copperleaf.** The sources give advice, not measured results for a business like this. The timing figures cover one week of payments only.
- **Whether customers would take a discount.** And what it does to margin.
- **How much time the reminders cost Rosa.**
- **Whether the survey behind the dispute claim fits Copperleaf.** I haven't checked its sample.

## How I got here: the four stages

### Stage 1: Requirements

- **The question:** "How could Copperleaf get paid faster?" (Amira)
- **Who decides, by when:** Amira. Proposed: within 14 days of reading this.
- **What "faster" means:** fewer invoices paid late, and less overdue money outstanding. Measured by the share paid on or before the due date, and the overdue total.
- **Done looks like:** one page that opens with the decision, with three actions that each have an owner, a date, a cost, a risk and a measure.
- **Status:** the question is written down. **Amira's agreement is pending.**

| Check | What to do | My result |
|---|---|---|
| Is it right: does the decider agree the question? | Show Amira the question, the meaning of "faster" and what done looks like, and get her agreement in writing | |
| Does it answer the question: is it written down? | Confirm the four bullets above say what Amira meant, in her words | |

### Stage 2: Research, with cited sources

Each quote is under 15 words. After opening the link, find it with Ctrl+F.

| # | Claim the plan uses | Source and exact words | What the source is |
|---|---|---|---|
| 1 | A reminder before or on the due date helps | Xero, "How to Reduce Payment Delays with Automatic Billing", https://www.xero.com/us/guides/how-to-reduce-payment-delays/ : "A simple reminder before or on the due date can make a real difference." | A software company's guide. Advice, no measured result |
| 2 | Pre-due reminders are commonly sent 3 to 7 days before | Stripe, "Payment reminders: A guide for businesses", https://stripe.com/en-gr/resources/more/what-is-a-payment-reminder-how-to-write-and-send-one-successfully : "Send upcoming payment reminders 3–7 days before the due date." | A payments company's guide. Advice, no measured result |
| 3 | What an early payment discount is | Shopify, early payment discount blog post (page title not shown to me), https://www.shopify.com/hk-en/blog/early-payment-discount : "the buyer receives a 2% discount if they pay the invoice within 10 days" | A software company's explainer of "2/10, net 30" |
| 4 | Discounts are typically small | NetSuite, "What Is an Early Payment Discount?", https://www.netsuite.com/portal/resource/articles/accounting/early-payment-discount.shtml : "Typical discounts fall in the 1% to 2% range." | A software company's article. No data shown in the snippet I saw |
| 5 | Invoice disputes delay payment | Vertex, "Three Ways to Reduce B2B Invoice Errors", https://www.vertexinc.com/resources/blog/three-ways-reduce-b2b-invoice-errors : "invoice inaccuracies cause disputes between buyers and sellers that inevitably delay payment" | A tax software company's survey article. Sample not checked |

All five sources are companies that sell related tools. They give advice and common practice. None measured the effect on Copperleaf.

| Check | What to do | My result |
|---|---|---|
| Is it right: does each source say what the plan claims? | Open each link, press Ctrl+F for the exact words and read around them | |
| Does it answer the question: what did each source count, and whom? | Read the page for what it counted. I haven't confirmed who was asked for numbers 3, 4 and 5 | |

### Stage 3: Analysis, in code

Figures marked **step 9** are compared with my checked figures in `october-report.md`, not worked out again. Figures marked **new** I worked out in code; check each in a spreadsheet. Open `step-05-behind-the-screen/start/figures.csv` (the checked copy, which is before Ben confirmed PAY-9037 on INV-4220, 495.46 and 17 days overdue).

| Figure | Value | Source | How to check it |
|---|---|---|---|
| Total open | 36,382.79 (39 invoices) | **step 9** | Matches `october-report.md`. In figures.csv the total is 36,878.25 minus 495.46 |
| Not yet due | 18,028.55 | **step 9** | Matches the report's "not yet due" band |
| Overdue, not disputed | 17,270.18 | **step 9** | The report's 1-30, 31-60 and 61-90 bands add to it |
| Disputed (INV-4199, 33 days overdue) | 1,084.06 | **step 9** | Matches the report |
| Harbourline total owed, all overdue | 10,211.79 | **step 9** | Matches the report's balance table |
| Overdue, including disputed | 18,354.24 (15 invoices) | **new** | In figures.csv, filter `days_overdue` above 0 and sum `amount_open`: 18,849.70. Subtract 495.46 |
| Share of open that is overdue | 50.4% | **new** | 18,354.24 divided by 36,382.79 |
| Harbourline's share of overdue | 55.6% (5 invoices) | **new** | Filter customer, sum, divide by 18,354.24 |
| Top three customers' share of overdue | 85.4% (15,678.22): Harbourline 10,211.79, Westgate College Catering 3,978.99, Maple Court Care Home 1,487.44 | **new** | Sum `amount_open` by customer for overdue rows |
| Overdue more than 30 days | 6,407.79 (34.9% of overdue) | **new** | Filter `days_overdue` above 30 and sum. Includes INV-4199 |
| Average days overdue, weighted by amount | 26.9 | **new** | Sum of amount times days overdue, divided by overdue total (after removing INV-4220) |
| Payments in week 44 with an invoice number in the reference | 39 of 42 | **new** | Count rows of `payments-week-44.csv` whose reference is a number in `invoices.csv` |
| Of those, received after the due date | 17 (44%), on average 21.4 days after it. 22 on or before | **new** | For each, date received minus the invoice's due date. Count above 0. **One week only, not a trend.** Combined references use the first invoice |

| Check | What to do | My result |
|---|---|---|
| Is it right: does each number recompute from the source, by a different method? | Check each **new** row in a spreadsheet, as the table says. Compare each **step 9** row with the report | |
| Does it answer the question: what does each number measure? | It is as of 2 November 2026, after the corrections in `corrections.csv`, counts disputed invoices as overdue, and shows no currency | |

### Stage 4: Synthesis, into a plan

| Check | What to do | My result |
|---|---|---|
| Is it right: does every action have an owner, a date, a cost and a risk? | Read the action table at the top. A cost marked "not measured" is meant to say so | |
| Does it answer the question: does the decision for Amira come first? | Check that it opens the page and says what she must decide | |

**Not chosen:** a push on disputes. INV-4199 is one invoice, 1,084.06 or 5.9% of overdue, and already follows the dispute process (6.1, 6.2).
