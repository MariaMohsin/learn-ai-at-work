# De-identification check: customers-for-analysis.csv

Made from `copperleaf/customers.csv` for an analysis of payment behaviour, where the tools are not approved for contact details.

## Kept

`customer_id`, `type`, `credit_limit`, `payment_terms_days`, `account_status`.

## Removed, and why

| Column | Does policy 10.2 require it? | Reason |
|---|---|---|
| `name` | **No.** 10.2 covers contact names, not business names | It identifies the customer, and the analysis does not need it (minimisation, chapter 10.2) |
| `contact_role` | **No.** A job role is not a contact name | The analysis does not need it (minimisation) |
| `contact_email` | **Not by name.** 10.2 names bank details and contact names, not email addresses | It is a contact detail, the tools are not approved for contact details, and the analysis does not need it |

The policy line: "Bank details are never uploaded to an AI tool. Contact names are removed or replaced with the customer's account number before data is shared with an AI tool, unless the tool is one the Owner has approved for that data." (10.2)

## Anonymous or pseudonymised?

**Pseudonymised, not anonymous.** `customers.csv` still links each `customer_id` to a name, so anyone with it can reverse the codes. Also, 20 of 30 rows have a combination of type, limit, terms and status that no other row has. Treat the file with the same care as the original, and keep `customers.csv` out of the analysis.

## Can the analysis still be done?

Yes, by matching `customer_id` to `invoices.csv`: 187 invoice rows, 0 with an ID missing from the new file. `invoices.csv` shows amounts, due dates, amounts paid and status, but no payment date. So it shows what is overdue or part paid, not how many days late a paid invoice was settled. That needs payment dates from the payments files.

## Checks Claude ran

- Rows: 30 in the original, 30 in the new file.
- Customer names found in the new file: 0. `@` found: 0.
- `customers.csv` unchanged while the file was made: yes.

## Limit of this check

Claude made the file by reading the original, contact columns included. That is acceptable with this fictional data. With real data, a person would remove the columns (for example in a spreadsheet) before any AI tool saw the file.
