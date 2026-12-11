## Independent review — evidence gaps and issues

**Review status: incomplete — source files missing**

I inspected `goal.md` and `rounds.md`. However, I could not locate the actual `bank-summary.md`, `figures.csv`, or `credit-and-collections-policy.md` in the accessible files.

That means I cannot honestly certify the figures or policy claims. I also won't treat the previous reviewer's grade of 3 as proof.

Here are the issues I can identify independently.

### 1. Findings

**Finding 1 — Currency is missing**

> "Total owed 36,878.25"

- **Problem:** No currency is specified. A banker cannot tell whether these amounts are USD, PKR or another currency.
- **Evidence:** The previous reviewer also acknowledges that neither figures.csv nor the policy identifies a currency.
- **Confidence:** High.

**Finding 2 — Hold status is unclear**

> "It does not confirm which reminders have been sent or whether a hold has been approved."

- **Problem:** This is appropriately cautious, but leaves the bank without the actual status of the largest overdue exposure.
- **What is needed:** Confirmation from the responsible person about whether a hold was proposed, approved or implemented.
- **Confidence:** High.

**Finding 3 — Hold trigger wording is potentially ambiguous**

> "The hold at day '60'"

Compared with:

> "More than 60 days overdue"

- **Problem:** These phrases can imply different rules. Exactly 60 days overdue is not the same as more than 60 days overdue.
- **What is needed:** Verify the precise policy wording and use it consistently.
- **Confidence:** High that the wording needs clarification; unable to independently verify the policy.

**Finding 4 — Source names are not bank-friendly**

> "Sources: `figures.csv`; `credit-and-collections-policy.md`"

- **Problem:** Internal filenames are less meaningful to a bank reader.
- **What is needed:** Identify these as Copperleaf Supply's outstanding-invoice records and Credit and Collections Policy.
- **Confidence:** High.

**Finding 5 — One-page requirement is not verified**

> "At about 400 words it should fit on one page."

- **Problem:** Word count alone does not establish that the rendered document fits on one page.
- **What is needed:** Inspect the actual PDF or rendered document.
- **Confidence:** High.

### 2. Numerical checks reported by the previous reviewer

These calculations are internally consistent, but I have not independently verified them against the missing CSV.

| Reported figure | Amount |
|---|---:|
| Total owed | 36,878.25 |
| Overdue | 17,765.64 |
| Disputed | 1,084.06 |
| Not yet due | 18,028.55 |

The arithmetic reconciles:

\[
17,765.64+1,084.06+18,028.55=36,878.25
\]

The reported age bands also reconcile:

\[
12,441.91+3,908.97+1,414.76=17,765.64
\]

**Confidence:** High in the arithmetic; not independently verified against source records.

### 3. Important checks still outstanding

| Check | Status |
|---|---|
| Correct largest customer | Not independently verified |
| Customer's total balance | Not independently verified |
| Oldest invoice and overdue age | Not independently verified |
| Correct reminder sequence | Not independently verified |
| Exact hold approval authority | Not independently verified |
| Treatment of disputed invoices | Not independently verified |
| Policy version is current | Not independently verified |
| Actual one-page layout | Not inspected |

### Overall assessment

The previous reviewer may be correct, but the claim that the summary passes all five criteria is not independently established.

**My conclusion:** The currency, hold-status disclosure, trigger wording and presentation need attention. More importantly, the numerical and policy verification remains incomplete.
