# Step 13: Where the work lives

Draft prepared by Claude at my request. Not yet checked by me.

## How the work was done

- **Claude itself runs somewhere else:** in Anthropic's cloud. Everything it writes in this chat is held there with the thread.
- **Reading and adding up Copperleaf's files** ran in a Linux shell on this computer, on my folder `learn-ai-at-work`.
- **Building the spreadsheet in brief 2** ran in Claude's own cloud workspace, which has the spreadsheet tools. The figures went there as a copy, and the finished file was written back to my folder.

## The five briefs

| # | Brief | Where the work ran | Where the result is kept now |
|---|-------|--------------------|------------------------------|
| 1 | Total of the credit limits | This computer: a script summed `copperleaf/customers.csv` in my folder. | A file in my folder: `work/briefs/01-credit-limits.md`. The answer (198,500) is also in this chat. |
| 2 | Overdue customers spreadsheet | Both. The figures were read on this computer. The spreadsheet was built and recalculated in Claude's cloud workspace from a copy of `figures.csv`. | A file in my folder: `work/briefs/02-overdue.xlsx`, with notes in `02-overdue.md`. A second copy of the sheet, the build script and the `figures.csv` copy stay in Claude's cloud workspace for a limited time. |
| 3 | Invoices due 2 to 6 November | This computer: a script read `figures.csv` (the step 02 copy) in my folder. | A file in my folder: `work/briefs/03-due-this-week.md`. Also in this chat. |
| 4 | The Westgate remittance | This computer: the email, `payments-week-44.csv` and `invoices.csv` were read from my folder. | A file in my folder: `work/briefs/04-westgate-remittance.md`. Also in this chat. |
| 5 | The note for Rosa | Written by Claude in the cloud, from the four results above, with no new file read. | A file in my folder: `work/briefs/05-note-for-rosa.md`. It was not sent to anyone. |

Nothing was a download. Claude did not send me a file through the chat, and I did not download one. All results were written straight into my folder.

## What is not saved yet

- The files are on this computer only. They are not committed or pushed, so they are not on GitHub.
- The check prompt and its answer, and my own check, are still empty in files 01 to 04.
- `work/my-checks.md` has no "How I checked" or "Result" entries yet.
- The audit of the briefs (which files were used, why the step 02 `figures.csv`, which files are new) exists only in this chat.
- My review of the ladder (job 1 agreed, job 2 not finished) exists only in this chat.

## If I deleted this thread

**Kept:** every file listed above, because they are in my folder on this computer. They do not depend on the thread.

**Lost:**
- The conversation: Claude's explanations, the audit, the ladder review and the reasons for each choice that are not written in a file.
- The copy of the sheet, the build script and the staged `figures.csv` in Claude's cloud workspace. The sheet in my folder stays.
- The thread's memory of what we found. A fresh thread would know only what the files say.

## Check the next day (to do)

Tomorrow, ask the coordinator for a fresh thread. Give it only: `What did we find in the five briefs yesterday?` Then write here what it got right from the files and what only the old chat knew.

- Result: (to fill in tomorrow)
