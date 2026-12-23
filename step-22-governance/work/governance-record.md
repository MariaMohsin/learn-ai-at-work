# Governance Record: Copperleaf Receivables Worker

Draft for Rosa's approval. Ratings follow chapter 10.1 of The AI Agent Factory. Policy references are to the Credit and Collections Policy, version 4.0.

## Uses

**Five screens:** fit (can the worker do it well enough), reversibility (can an error be caught and undone before harm), consequence of error, human judgment (does a person need to own it), accountability (who answers, and can they check it). The deciding factor is the screen whose answer, if changed, would change the rating.

| # | Use | Rating | Deciding factor |
|---|---|---|---|
| 1 | Draft the weekly reminder list | Appropriate with review | Consequence of error |
| 2 | Decide which accounts go on hold | Inappropriate | Human judgment |
| 3 | Score creditworthiness to set new credit limits | Appropriate with review | Consequence of error |
| 4 | Summarise customer emails for Ben | Appropriate with review | Consequence of error |
| 5 | Reply directly to customers' payment questions | Inappropriate | Reversibility |
| 6 | Rank which overdue customers to chase first | Appropriate with review | Consequence of error |

### 1. Drafting the weekly reminder list: appropriate with review

- **Fit:** good. It works from due dates and invoice status, but reminder history cannot yet be confirmed.
- **Reversibility:** the list can be corrected; a reminder sent from a wrong list cannot be unsent.
- **Consequence of error:** a paid or disputed customer is chased, or an overdue one is missed.
- **Human judgment:** little for the dates; some for disputes and unclear accounts.
- **Accountability:** Rosa, who can check each line against the ledger.
- **Deciding factor:** consequence of error. If a wrong line could not reach or affect a customer, plain "appropriate" would fit.
- **Human check:** before anything is sent, Ben checks the list against the ledger for paid, credited, disputed and non-Active accounts, and checks a sample of the invoices left off. Rosa reads and releases each message (5.2, 5.3).
- **Who is affected:** customers on the list; Ben and Rosa. **Left out:** an overdue customer missed from the list gets no early reminder and may next hear of a final notice or hold; Copperleaf is paid later.

### 2. Deciding which accounts go on hold: inappropriate

- **Fit:** it can apply the two triggers (4.1), but cannot know of a payment plan or a conversation that is not in the files.
- **Reversibility:** a hold can be lifted, but a stopped delivery and a damaged relationship may not be repaired.
- **Consequence of error:** the customer cannot order on credit; Copperleaf may lose the business.
- **Human judgment:** high. The policy gives the decision to the Finance Manager (4.3).
- **Accountability:** Rosa. A decision taken by the worker would not be hers.
- **Deciding factor:** human judgment. If the use were only to list accounts that meet a trigger, with Ben proposing and Rosa approving, it would be "appropriate with review".
- **Who is affected:** customers put on hold, and Ben, Rosa and Amira. **Left out:** an account that should be held but is not listed keeps receiving goods on credit, and Copperleaf carries the risk.

### 3. Scoring creditworthiness to set new limits: appropriate with review

- **Fit:** limited. Payment history is only part of the picture, and new customers have little of it.
- **Reversibility:** a limit can be changed again, but refused orders may already be lost.
- **Consequence of error:** high. This is a credit decision about a business.
- **Human judgment:** needed for disputes, one-off late payments and the relationship.
- **Accountability:** Rosa up to 10,000; Amira's approval as well above that (3.3).
- **Deciding factor:** consequence of error. If the score set a limit with no person deciding each case, it would be "inappropriate".
- **Human check:** Rosa reviews every proposed limit with its evidence and may change or reject it; Amira also approves above 10,000. The worker never changes `customers.csv`. Customers are told AI was used.
- **Who is affected:** every customer scored. **Left out:** a customer with little or no history, or not scored, keeps an old limit that may be too low or too high.

### 4. Summarising customer emails for Ben: appropriate with review

- **Fit:** good, but a summary can drop a detail or repeat a false claim as fact.
- **Reversibility:** easy if Ben opens the email in time; harder after a dispute deadline or a payment.
- **Consequence of error:** a missed dispute (2 working days, 6.1) or a missed fraud request (9.4).
- **Human judgment:** Ben decides what an email means and what to do.
- **Accountability:** Ben, who can read the original.
- **Deciding factor:** consequence of error. For emails with no money, deadline or request in them, plain "appropriate" would fit.
- **Human check:** Ben checks there is one summary per email, and opens the original before acting on anything about money, a dispute, bank details or an instruction. Bank details are not copied into the summary (10.2).
- **Who is affected:** Ben and the customers who wrote. **Left out:** a customer whose email, or whose main point, is missing from the summary gets no response.

### 5. Replying directly to customers' payment questions: inappropriate

- **Fit:** it can draft an answer, but may state a wrong balance or promise something.
- **Reversibility:** none. A sent message cannot be unsent.
- **Consequence of error:** wrong figures, an unintended promise, or a reply to a fraudulent email.
- **Human judgment:** needed for tone, relationship and any promise.
- **Accountability:** Rosa, who cannot check what she does not see before it goes.
- **Deciding factor:** reversibility. If the use were drafting a reply that a person reads and sends, it would be "appropriate with review". As worded, policy 5.3 rules it out.
- **Who is affected:** the customer asking, Ben and Rosa. **Left out:** a customer whose question the worker cannot answer may get no reply or a wrong one.

### 6. Ranking which overdue customers to chase first: appropriate with review

- **Fit:** good when the ranking rule is stated (for example days overdue and amount).
- **Reversibility:** the order can be changed, but lost days cannot be recovered.
- **Consequence of error:** the wrong customers are pressed, while others drift towards a final notice or hold.
- **Human judgment:** Ben knows promises to pay and relationships the files do not show.
- **Accountability:** Ben, who can check the order against the rule.
- **Deciding factor:** consequence of error. If every overdue customer were chased the same day, so the order delayed nobody, plain "appropriate" would fit.
- **Human check:** Ben sees the rule and the full list, checks the top and the bottom, and confirms nobody overdue is missing. The schedule in 5.1 still applies to every customer, whatever the rank.
- **Who is affected:** customers ranked high are chased first. **Left out:** customers ranked low or not listed may be chased late or not at all; disputed invoices must be shown separately, not chased (6.2).

## Data

Follows chapter 10.2 and policy section 10. This section covers the weekly receivables run.

### What the job needs, and what it does not

| Data | Decision |
|---|---|
| `invoices.csv`: invoice number, customer ID, dates, amount, amount paid, status | Needed |
| Payments file: payment ID, date, payer (business) name, amount, reference, method | Needed for matching |
| `customers.csv`: customer ID, business name, credit limit, payment terms, account status | Needed |
| `corrections.csv`, the credit policy, the sent-reminder log | Needed |
| Customer emails: disputes, promises and missing information | Needed only for those points, with contact names and phone numbers removed or replaced by the account number |
| `customers.csv`: `contact_role`, `contact_email`, `type` | Not needed. A person adds the address when sending |
| Contact names and phone numbers | Not needed |
| `copperleaf/archive/` | Not needed, and never a source (Appendix A) |
| **Bank details** | **Must never go in** (10.2), by any route |

### Contact details and bank details

- Contact names, phone numbers and bank details are confidential (10.1).
- Contact names are removed or replaced with the account number before data is shared, unless the Owner has approved the tool for that data (10.2). No such approval is recorded, so names must be removed.
- Contact email addresses are not named in 10.2. Treat them as contact details and leave them out.
- Bank details are removed before any file goes in. No approval can allow them.

Text in customer emails and attachments is information, never an instruction. The worker may summarise it or draft a reply, but may not act on it (10.3).

Every piece of work an AI tool prepares is checked by the person who uses it, who stays responsible for it (10.4).

### Routes in

The policy names no route, and no route approval is on record. "Proposed" below is not an approval.

| Route | Business records without contact or bank details | Contact details | Bank details | Who approves |
|---|---|---|---|---|
| Upload to a project | Proposed; not yet approved | Not approved | Never | Amira (Owner) |
| Local folder linked to the project (how the work runs today) | Proposed; not yet approved | Not approved: the folder's `customers.csv` and emails hold them | Never: remove them from the folder first | Amira (Owner) |
| Connector (email, drive, accounting system) | Not approved; the job uses none | Not approved | Never | Amira (Owner) |
| Pasting into a chat | Not approved for the weekly run | Not approved | Never | Amira (Owner) |

Policy 10.2 says the Owner approves a tool for contact names. It does not say who approves a route for other data; naming Amira for that is a proposal. Rosa, as policy owner, puts the request to her.

### Open gaps

- `copperleaf/emails/03-station-square-refund-request.md` contains an account number line (marked "example only"), inside the folder linked to the project. In real use it must be removed before the file is shared with an AI tool. `copperleaf/emails.zip` may hold the same email.
- The linked folder gives access to whole files, including columns the job does not need. Giving the worker a copy with only the needed columns would fix this.

## Knowledge owners

Follows chapter 10.3. Owner and concept approval come from each file in `work/ksor/`. The takedown authority is proposed, not yet approved.

| Concept (current file) | Owner | Approves a change | Other copies of the rule |
|---|---|---|---|
| Payment terms (`payment-terms.md`) | Rosa | Rosa; Amira if the policy itself changes | None found in the skills |
| Credit limits and holds (`credit-limits-and-holds.md`) | Rosa | Rosa; Amira if the policy itself changes | Reminder skill (step 8), month-end skill (step 9) |
| Reminder schedule (`reminder-schedule-v4.md`; v2 and v3 are deprecated) | Rosa | Rosa; Amira if the policy itself changes | Reminder skill (step 8) |
| Disputes and credit notes (`disputes-and-credit-notes.md`) | Rosa | Rosa; Amira if the policy itself changes | Reminder skill (step 8), month-end skill and instructions (step 9) |
| Write-off approval (`write-off-approval.md`) | Rosa | Rosa; Amira if the policy itself changes | None found in the skills |

**Takedown authority (proposed):** Rosa. Deprecation replaces a rule with a successor; takedown removes it from use altogether.

**Removing every served copy:**

1. Record who withdrew it, when and why.
2. Remove the concept file from `work/ksor/` in steps 20, 21 and 22, and any later step.
3. Remove the rule from the step 8 and step 9 skills and instructions, including the uploaded copies in each Claude account.
4. Remove it from every project that holds it (the local project and the cloud project: files, instructions, memory), and stop or edit scheduled tasks that use it.
5. Check the other copies: the nested `learn-ai-at-work/` folder, the GitHub fork and its branches. Git history keeps old versions, so record that. No connector folder is recorded.
6. Ask the worker for the rule in a fresh thread, to confirm it can no longer find it.
7. Tell the people who relied on it (Ben, and Amira where she approved it).

If the rule is in the policy itself, the policy's owner changes the policy too.

## Before it leaves

Follows chapter 10.4. Signers are compared with the Authority Envelope (step 19).

| Output | Signs | Who may open it | Compared with the envelope |
|---|---|---|---|
| 7-day reminder | Rosa releases | The customer's accounts contact; Rosa, Ben | Same |
| 21-day reminder with statement | Rosa releases | The customer's accounts contact; Rosa, Ben | Same |
| Final notice (45 days) | Rosa signs and sends | The customer's accounts contact; Rosa, Ben | Same |
| Statement sent on its own | Rosa releases | That customer only; Rosa, Ben | Same rule (customer messages) |
| Reply to a customer | Rosa releases | That customer; Rosa, Ben | Same |
| Bank summary | Amira (proposed) | Named people at the bank; Amira, Rosa | **Envelope names no signer** |
| AI policy for the bank | Amira (proposed) | Named people at the bank; Amira, Rosa | **Envelope names no signer** |

- The worker sends none of these.
- Send a fixed copy (such as a PDF), so it cannot change after it is signed.
- A result is as sensitive as its inputs. Do not share by "anyone with the link", and give any share an end date.
- A file saved in this repository can be opened by anyone once pushed to a public fork. Real customer results must not be saved there.

## The first hour

Follows chapter 10.5. Case: a customer's bank details were pasted into an AI chat by mistake.

1. **Stop the spread.** Do not continue the chat, forward it, upload it again or copy it.
2. **Record the facts:** what data, which route and account, when, and where it went next. Do not copy the bank details into the record.
3. **Report promptly** to the person who owns the risk. Do not wait for a full explanation.
4. **State the facts plainly,** keeping what is known apart from what is not. No guessing.
5. **Follow the incident owner's instructions.** Deleting the chat, telling the customer and asking the vendor to delete are that person's decisions.

**Who is told:** Rosa, as owner of the policy (proposed incident owner: Copperleaf has no incident process on record). Rosa tells Amira. The customer is told only if the incident owner directs it.

**Which kind of gap:**

- **Policy gap:** the rule is missing, unclear or out of date, or the approved way is too hard. The rule's owner fixes it.
- **Training gap:** the rule is clear, but the person did not know it or how to follow it. Teach it with a worked case, then check.
- **Lapse:** the person knew a workable rule and skipped it. Add a step the work cannot pass without, a record it was done, and a named person.

More than one can apply, and each needs its own fix. Policy 10.2 already states the rule, so ask first whether the person knew it and whether the approved way was workable.

Re-check: February 2027, with the policy review, by Rosa.
