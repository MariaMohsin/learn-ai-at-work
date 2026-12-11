# Step 04: Goal and grading guide

## Goal

A one-page summary of what Copperleaf Supply's customers owe as of Monday 2 November 2026, for the bank to read before it renews the overdraft. It gives the total owed and the overdue amount by age band, names the largest single exposure and says what the credit policy does about late accounts. Every statement is true to `step-02-three-deliverables/work/claude/figures.csv` or `copperleaf/policies/credit-and-collections-policy.md`, and a banker can read it without asking what anything means.

**Pass rule:** every criterion scores at least 2. A wrong or untraceable figure or claim fails the summary, whatever the other grades.

**Definitions:** "Overdue" in the headline excludes disputed invoices, which are shown separately. "Largest single exposure" means the customer owing the most in total, not the largest invoice.

## 1. Totals and age bands

- **1, not yet:** The date, total or overdue amount is missing or wrong, a band is missing, or the parts don't add up to the total.
- **2, meets:** Gives the date, total owed, overdue total, each overdue band (1–30, 31–60, 61–90 days), not yet due and disputed. They add up exactly, and the disputed amount is stated as past due but not in the overdue total.
- **3, exceeds:** All of 2, in one table that shows each amount's share of the total, readable at a glance.

## 2. Largest single exposure

- **1, not yet:** No customer is named, the wrong one is named, or the amount is wrong.
- **2, meets:** Names the customer, its total balance and how much of that is overdue.
- **3, exceeds:** All of 2, plus its share of the total owed and of the overdue amount, and the age of its oldest invoice.

## 3. What the policy does about late accounts

- **1, not yet:** Missing, vague or wrong, uses a superseded rule, or says an action has happened when the sources don't show it.
- **2, meets:** Gives the reminder steps, the hold trigger for lateness (more than 60 days overdue) and what a hold means. Says if the largest exposure has passed that trigger.
- **3, exceeds:** All of 2, plus who proposes and approves a hold and how disputed invoices are treated, in a few lines.

## 4. True to the sources

- **1, not yet:** Any figure or claim is wrong, rounded without saying so, or can't be traced.
- **2, meets:** Every figure matches or can be calculated from `figures.csv`, every policy claim matches the policy, and the sources are named.
- **3, exceeds:** All of 2, and each policy claim cites its section. It is clear what is a rule and what has actually been done.

## 5. Clear to a bank, on one page

- **1, not yet:** Longer than a page, or uses internal codes, unexplained terms or working notes.
- **2, meets:** One page in plain English, with no customer codes, invoice numbers or internal jargon.
- **3, exceeds:** All of 2, and the total, overdue amount and largest exposure are clear within the first few lines.
