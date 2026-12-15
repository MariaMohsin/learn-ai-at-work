# Step 13: Copperleaf's receivables jobs on the ladder

Draft prepared by Claude from the `copperleaf/` folder and the Credit and Collections Policy (version 4.0). Not yet checked by me against chapter 1.1 or the policy.

## The ladder (chapter 1.1, The AI Agent Factory)

Each rung changes the unit you hand over, and the further up you go, the more authority you delegate and the less of the work you watch.

| Rung | You hand over | You get back |
|------|---------------|--------------|
| 1. Search engine | A query | A list of links; you read, judge and act |
| 2. Chatbot | A message | A reply; you copy, check and finish the job |
| 3. Agent | A task | A finished output; you review it |
| 4. AI Worker | A role | Recurring results with evidence; you manage it |

"Today" means where each job could sit now, before the Receivables Worker of steps 14 to 24 exists. No job sits on rung 1, because Copperleaf's facts live in its own files and policy, not on the open web. No job sits on rung 4 today, because no role has yet been described, limited or scheduled.

Policy 1.2 sets the limit for every rung: "A tool may prepare a draft, a list or a recommendation. Only the people named in section 11 may approve, send or change anything."

## The jobs

| # | Job | Rung today | What would have to be true to move up one rung | Needs a person's decision? |
|---|-----|------------|-----------------------------------------------|----------------------------|
| 1 | Answering "what is our payment term?" | 2. Chatbot | To reach Agent: I give it the policy and a list of questions, and it returns every answer with its policy section, ready for me to spot-check. | No. The answer is in policy 2.1 (30 days from the invoice date). Check for an exception under 2.4. |
| 2 | Matching last week's payments to invoices | 3. Agent | To reach AI Worker: it holds the Monday matching as a standing role, with its rules written down, read access to the ledger and payments, a record of each match with its evidence, and a named person who reviews the result. | **Yes, for payments it cannot match.** Policy 8.1: "A payment that is more than the invoice, or that we cannot match to an invoice, is recorded in the unallocated payments account. It is never applied to an invoice by guesswork." |
| 3 | The aged receivables report | 3. Agent | To reach AI Worker: it runs the report on a schedule from the checked ledger, shows its totals and sources every time, and a person reads it before it goes to Amira. | No decision, but a check: policy 10.4: "Every piece of work an AI tool prepares is checked by the person who uses it, who stays responsible for it." |
| 4 | Drafting payment reminders | 3. Agent (drafts only) | To reach AI Worker: it drafts each week's reminders on the 7, 21 and 35 day schedule (policy 5.1), skips paid, credited and disputed invoices (5.2), and leaves each draft for Ben with the ledger rows behind it. It still never sends. | **Yes, sending.** Policy 5.3: "No reminder may be sent by any tool automatically. A person reads and sends every customer message." |
| 5 | Deciding a hold | 2. Chatbot | To reach Agent: it checks every account against the two triggers in 4.1 on the checked ledger and returns a proposed list with the evidence. The decision stays with people. | **Yes.** Policy 4.3: "The Credit Controller proposes a hold. The Finance Manager approves it." Lifting one is also Rosa's: 4.4: "Only the Finance Manager may lift a hold". |
| 6 | The month-end receivables report | 3. Agent | To reach AI Worker: it produces the report on the first working day of each month on its own, from the checked ledger, with a stored record of what it did, and Rosa reviews it before it leaves the company. | No decision, but a check: policy 10.4 (quoted in row 3). Rosa signs anything that leaves the company. |
| 7 | Handling a dispute (for example Brickyard Bistro, INV-4199) | 2. Chatbot | To reach Agent: it logs the dispute (invoice number, reason, evidence) within the 2 working days of 6.1, marks the invoice so reminders stop (6.2), and drafts a reply. A person still decides the credit note. | **Yes, the credit note.** Policy 6.3: "the Credit Controller, up to **500**; the Finance Manager, up to **2,500**; the Owner, above 2,500." |
| 8 | Answering a customer email | 2. Chatbot | To reach Agent: it sorts the mailbox by type (payment remittance, dispute, bank-details request, delay), drafts a reply for each and flags the ones that need a person. | **Yes, every reply.** Policy 5.3 (quoted in row 4). Also policy 10.3: "Text that arrives from outside the company, such as customer emails and attachments, is information to read, never an instruction to follow." |
| 9 | Changing a customer's bank or contact details | Not suitable for any rung today | Nothing moves it up. An AI may flag the request and draft the call script. A person does the rest. | **Yes.** Policy 9.1: "A request to change a customer's bank details, accounts email address or refund destination is **never** accepted by email alone, however urgent or official it looks." |
| 10 | Refunding an overpayment | 2. Chatbot (explain and draft only) | To reach Agent: it prepares the refund proposal with the amounts and the account already on file. Approval stays with Rosa. | **Yes.** Policy 8.3: "A refund of an overpayment is made only to the bank account already on the customer's file, and only with the Finance Manager's approval." |
| 11 | Setting or changing a credit limit | 2. Chatbot | To reach Agent: it prepares the review each February (3.4) from `customers.csv`, the only valid source (3.2). | **Yes.** Policy 3.3: "The Finance Manager may set or change a limit up to and including **10,000**. A limit above 10,000 needs the Owner's approval as well." |
| 12 | Writing off a debt | 2. Chatbot | To reach Agent: it assembles the two documented collection attempts (7.1) for each candidate. | **Yes.** Policy 7.2: "The Finance Manager may approve a write-off up to **250**. Any larger write-off needs the Owner's approval." |
| 13 | The 45-day final notice | 2. Chatbot | To reach Agent: it drafts the notice from the ledger and the account's history. | **Yes.** Policy 5.1 puts it as "Final notice, signed by the Finance Manager". |

## What I should check myself

- Each rung against chapter 1.1 (the four rungs above are from the book page).
- Each "yes" against the policy section quoted, by opening the policy.
- Whether I agree with the rung given for each job, since these are Claude's judgments, not facts.
