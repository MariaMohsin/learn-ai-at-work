## Before the brief

Ben's one line: "Do the Monday receivables run. Everything's in the copperleaf folder."
The run was not carried out. These are the things a worker would have to guess.

### Outcome: what should exist at the end
- What "the run" covers: payment matching, aged report, reminders, statements, 35-day call list, final notices, hold proposals, or only some of these.
- Whether reminders are only drafted, or also expected to go out.
- How anyone can tell it is finished: there is no "Done when" test.

### Context: who it is for, and which source wins
- The run date: "Monday" could be 2 November 2026 or the day the run is started.
- Who reads it next: Ben, Rosa or Amira.
- Which policy rules apply, and whether the superseded rules in Appendix A are excluded.
- Which source wins on credit limits and terms: customers.csv or the sheet in archive/ (policy 3.2 says customers.csv).
- Whether decisions already confirmed (Rosa's decisions, the step 9 corrections.csv) apply. They are outside the copperleaf folder, so "everything's in the copperleaf folder" leaves them out.
- How to treat the customer emails: as information, or as requests to act on (policy 10.3 says information).
- What to do when the policy or the files do not settle a case.

### Format: the shape the next reader needs
- Which files to produce, what to call them and where to save them. The copperleaf folder is not the place: its files are not to be edited.
- The columns: for example the evidence for each match, the age band, and the policy section for each reminder.
- Whether each result opens with control totals (row count and total).
- What a reminder looks like. Policy 5.2 refers to approved templates, and I found no template file.
- How the items that need a person are listed.

### Constraints: content rules and how far the worker may go
- Whether it may only draft, or also send, record or change anything (policy 1.2 and 5.3).
- Whether it may write to the ledger or mark invoices paid.
- What to do with a payment it cannot match or an overpayment (policy 8.1: never applied by guesswork).
- Whether disputed invoices are left out of reminders (policy 5.2 and 6.2).
- Whether amounts are kept exactly as recorded and every rule is cited by section.
- Where it must stop and wait for a person.
- Whether contact names and other confidential data may appear in the output (policy 10.1 and 10.2).

## Steps Ben might add that are method, not controls

Ben's line contains no steps. These are ones he might well add. A capable new colleague could do each another way and not be wrong.

| Step Ben might add | Why it is method |
|---|---|
| "Open invoices.csv and the payments file side by side." | How the files are read does not change what must be true of the result. |
| "Match on the reference first, then the name, then the amount." | The order of looking is the worker's choice. The control is that nothing is applied by guesswork (8.1). |
| "Go through the customers one at a time, A to Z." | The order of work has no effect on the totals. |
| "Do it in a spreadsheet and sort by due date." | The tool and sorting are the worker's choice. A required sort order for the reader belongs under format. |
| "Count the days overdue on a calendar for each invoice." | Any correct way of counting will do. The control is the reminder schedule (5.1). |

Not method, so they stay if Ben says them: drafts only and a person sends (5.3); no reminder for a paid, credited or disputed invoice, and drafts checked against the ledger before sending (5.2); unmatched payments go to a person (8.1).

## Stage 3 review: observed weaknesses (as observed before the iterations below)

1. **Reminder history.** The brief does not require checking reminder history before drafting. Harbourline's 29 October email ("Thank you for your reminder") shows why this matters: a reminder had already reached them.
2. **Templates and statements of account.** The brief asks for approved templates and marks a draft "template missing" when there is none, but it does not say to check for them, or where, before drafting. It does not require the statement of account that the second reminder needs (5.1), and none was prepared for INV-4206 or INV-4207.
3. **Final notice.** The brief does not spell out what a final notice needs: complete wording, a pay-by date, and the Finance Manager's signature (5.1, 11). It says only Rosa releases messages. The pay-by date is a review suggestion; I found no policy line requiring it.

## Iteration 1: reminder-history constraint

- **Weak result:** reminders were drafted without checking whether that stage had already been sent.
- **Part that caused it:** Constraints.
- **Change:** before drafting any reminder, check the customer's previous email and reminder history; if it cannot be confirmed, stop and flag the case for human review.
- **Test (stage 3 only, as of 2 November 2026, results in `runs/claude/iteration-1/`):** all eight invoices were held because history could not be confirmed. No drafts were made and nothing was sent. Run in the same chat that wrote the brief, so not a fresh-thread test.

## Iteration 2: maintained sent-reminder log

- **Weak result:** there was no defined record to check, so all eight invoices were held.
- **Part that caused it:** Constraints.
- **Change:** check a maintained sent-reminder log (customer, invoice number, reminder stage, date sent, sender); if it is missing or the history cannot be confirmed, stop and flag the invoice. Never assume a reminder was or was not sent.
- **Test (stage 3 only, as of 2 November 2026, results in `runs/claude/iteration-2/`):** run and reviewed, with issues outstanding. All eight written reminders due are held (10,091.84), seven invoices are excluded (8,262.40), nothing was drafted or sent. Not a blind test, and the review was made in the same chat as the run. After the review, human-review actions and statement notes were added by hand; the brief was not rerun.
- **Outstanding:** reminder history and the log's completeness date are unconfirmed; the statements for INV-4206 and INV-4207 are not checked or approved for use; no record shows the human actions on INV-4141, INV-4193 and INV-4196 have been taken; the Station Square report to Rosa is drafted, not sent.
- **Since defined:** path `step-17-four-part-brief/work/sent-reminder-log.csv`; owner: the Credit Controller; headings: customer, invoice_number, reminder_stage, date_sent, sender. The log has been created with headings only, no entries.
- **Still open:** the completeness date (from when the log holds every reminder sent) is unresolved.

**Outcome note:**

- No reliable completeness start date could be established from the available files.
- The Credit Controller must verify the date using actual sent-mail records.
- Until verified, the brief must hold any invoice whose reminder history cannot be confirmed.
- A missing entry in the new log must never be treated as proof that no reminder was sent.
