# Feature choices for the Copperleaf Receivables Worker (Draft 1)

Written 15 December 2026, using chapter 2.4 of The AI Agent Factory. Jobs are the eight Responsibilities in `role-contract.md`.

## Rules used (chapter 2.4)

- **Project:** work that reuses the same instructions and files.
- **Skill:** a procedure followed the same way every time. General rules belong in project instructions.
- **Code execution:** totals and analysis of files and numbers, so figures are computed and not guessed. It checks arithmetic, not whether each row belongs.
- **Research:** many outside sources that must be checked and cited.
- **Connector:** information kept in another app that keeps changing.
- **Scheduled task:** a trigger that starts a run. Each run starts fresh and rebuilds from durable records.
- **Memory:** preferences and settled points, never stable facts, which belong in files.

## The eight jobs

| # | Job | Needs | Does not need | One line why |
|---|-----|-------|---------------|--------------|
| 1 | Payment matching | Project, skill (the step 9 matching rule), code execution | Research, connector, scheduled task | The files and rules are reused each week, a procedure must run the same way, and totals must be computed. |
| 2 | Aged receivables report | Project, code execution | Skill, research, connector, scheduled task | It sums and ages invoices from the same files, and no separate procedure exists yet for it. |
| 3 | Month-end receivables report | Project, skill (the step 9 month-end skill), code execution | Research, connector, scheduled task | The step 9 skill already holds its fixed steps, and its figures must be computed. |
| 4 | Stage list, statements and reminder drafts | Project, skill (the step 8 reminder-drafting skill), code execution | Research, connector, scheduled task | Days overdue and statement totals are calculations, and the wording follows one procedure every time. |
| 5 | Hold proposals | Project, code execution | Skill, research, connector, scheduled task | The two triggers in 4.1 are computed on the same files, and the rule can stay in project instructions until it repeats. |
| 6 | Dispute log | Project | Skill, code execution, research, connector, scheduled task | It is one short entry from a customer's email and the invoice record, and nothing needs calculating. |
| 7 | Customer email triage | Project | Skill, code execution, research, connector, scheduled task | It is reading and sorting text, and the emails arrive as files (10.3), so there is nothing to connect to. |
| 8 | Decision packs | Project, code execution | Skill, research, connector, scheduled task | Limits and amounts must be added up from `customers.csv` and the ledger, and nothing in the pack needs outside facts. |

## Across all jobs

- **Research: none.** Every fact is in Copperleaf's own governed files. A web search could bring in outside text the policy has not approved.
- **Connector: none today.** The data are files in the folder. If Copperleaf's ledger moved into another app, a read-only connector would fit jobs 1, 2 and 5, because that information keeps changing. A mail connector stays out, because it would open a path to sending (5.3).
- **Scheduled task: none.** The Worker is Delegated, so a brief starts each job, and a schedule is a trigger and not a surface. Jobs 1 to 5 are the candidates if it later becomes Standing, with each run rebuilding from the policy, the files and the run history. The hourly "Payment reminder" task from step 8 is not part of this Worker.
- **Memory:** only approved formatting preferences and corrections to procedures. Stable facts stay in files.
- **Skill gaps:** jobs 2, 5, 6, 7 and 8 have no skill yet. Write one only when a job's steps start repeating in the same way.
