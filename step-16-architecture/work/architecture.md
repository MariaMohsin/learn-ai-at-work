# Architecture of the Copperleaf Receivables Worker

The Worker as it is today in this bootcamp. Layers and verbs follow chapter 4.1 of The AI Agent Factory: https://agentfactory.panaversity.org/ai-worker-paradigm/the-architecture-in-one-picture/five-layers/

| Layer | Verb | What it is today | Where it lives (app, folder, file) | Rented or owned |
|---|---|---|---|---|
| Channels | connect | The `learn-ai-at-work` project's main chat and its threads, used by the learner for Copperleaf's work. The contract also names Rosa and Ben as users. There is no email, messaging or customer-facing channel: customer emails arrive only as files put in the folder. | Claude app, `learn-ai-at-work` project. No file in the repo holds the chat itself. The contract describes it in `step-16-architecture/work/role-contract.md`, section 5 ("Channels"). | Rented (Anthropic's app) |
| Runtime | executes | Claude working as an agent: it takes a brief and carries it out, reading files, running code and writing results. The contract's starting model is Claude Sonnet 5.5 at default effort, not yet tested on the evaluations. Nothing starts it automatically for this Worker. | Claude desktop app, `learn-ai-at-work` project linked to the local folder `learn-ai-at-work/`. The computer must be on and the app open. Some sessions run in Anthropic's cloud and reach the folder through the desktop app. Choices are recorded in `step-16-architecture/work/role-contract.md`, section 5 ("Runtime needs"), and `step-14-role-contract/work/feature-choices.md`. | Rented (Anthropic's harness and model) |
| Memory | remembers | Claude app, as seen from this chat on 16 December 2026: bootcamp progress and a chat-naming preference, with no Copperleaf policy figures, balances, bank details or contacts. ChatGPT: not checked. Allowed: only formatting preferences and corrections to procedures that Rosa has approved, plus pointers to where to look. If memory and the policy disagree, the policy wins and the difference is flagged to Rosa. | The Claude account and the `learn-ai-at-work` project's memory; no file in the repo. The rules for it are in `step-16-architecture/work/role-contract.md`, section 3 ("Memory"). | On the line between rented and owned: the approved preferences are Copperleaf's, but they are stored in Anthropic's app under the learner's account |
| KSoR | knows | The Credit and Collections Policy, version 4.0: owner Rosa, approved by Amira on 20 February 2026, effective 1 March 2026. Other files and skills repeat parts of it without that approval (list below). | Repo file `copperleaf/policies/credit-and-collections-policy.md` | Owned (Copperleaf's policy, a file in the repo) |
| SSoR | tracks | No real SSoR yet: there is no case file per matter. State is scattered over ledger files, reports and run notes. `corrections.csv` is a start: it records who confirmed a match, but covers only confirmed matches. | `step-09-month-end-setup/work/month-end/corrections.csv` and the files listed below | The files are Copperleaf's (owned), but the layer is missing |
| DSoR | acts | Does not exist. The Worker acts only on files, with the learner's access, and no governed door checks an action or records it (details below). | No app, folder or file of its own. The limits are written in `step-16-architecture/work/role-contract.md`, sections 3 and 4. | Neither: the layer is missing. The app's permission prompts are rented. |

Copperleaf rents the channel and the runtime. The files that describe them are in the repo, but the app, harness and model are not Copperleaf's.

## KSoR: copies of the rules

Quotes are for the 45-day final notice. Search each file for the quoted words.

| Copy | Quote |
|---|---|
| `copperleaf/policies/credit-and-collections-policy.md`, 5.1 (the approved policy) | "Final notice, signed by the Finance Manager" |
| Same file, section 11 | "Final notice (45 days)", with Draft (Credit Controller) and Sign and send (Finance Manager) |
| `step-08-shared-worker/work/skills/copperleaf-reminder-drafting/SKILL.md` (the `.zip` beside it is identical) | "Draft the final notice for Rosa to review and sign" (45 to 59) |
| The `copperleaf-reminder-drafting` skill in the Claude account (no repo path) | "Draft the final notice for Rosa to review and sign" (45 to 59) |
| `step-03-behind-the-screen/work/desk-sheet.md` | "for a final notice (45 days), the Credit Controller drafts" |
| `step-03-behind-the-screen/work/reminder-list-run-1.md` | "Final notice, signed by the Finance Manager" |
| `step-04-second-opinion/work/bank-summary.md` and `bank-summary.pdf` | "Final notice, signed by the Finance Manager" |
| `step-05-overnight-client-job/work/brief.md` | "Final notice, with a signature line for the Finance Manager" (45 to 59) |
| `step-09-month-end-setup/work/month-end/build_report.py` and `october-report.md` | "45-day final-notice stage (45 to 60 days)" |
| `step-09-month-end-setup/work/month-end/skill/copperleaf-month-end/SKILL.md` | "the Finance Manager signs and sends" (no day given) |
| `role-contract.md` in the `work/` folders of steps 14, 15 and 16 | "7 and 21 day reminders and the 45-day final notice" |

Project instructions: no final notice rule. They do repeat the release rule: "Rosa, the Finance Manager, releases customer messages herself".

`copperleaf/README.md` mentions a final notice but gives no day. `copperleaf/archive/credit-limits-2025.csv` holds superseded figures and is not a copy of this rule. Run records and class notes that mention a final notice are not listed.

### Differences

- Where the stage ends: the reminder skill and the brief say 45 to 59 days; the month-end script and report say 45 to 60.
- Who drafts: policy section 11 says the Credit Controller; the role contract has the Worker draft it.

## SSoR: where each matter's state is today

### PAY-9037 (Riverside Deli, 495.46, INV-4220)

| File | What it holds |
|---|---|
| `copperleaf/payments-week-44.csv` | The payment as received, reference "OCT STATEMENT" |
| `step-01-first-whole-job/work/claude/payment-matches.csv` | Needs a person |
| `step-01-first-whole-job/work/claude/summary-for-rosa.md` | Hold unallocated until Riverside confirms |
| `step-02-three-deliverables/work/my-checks.md` | Hold as unallocated |
| `step-03-behind-the-screen/work/reminder-list-run-1.md` | Warning on INV-4220: a payment may be received but not matched |
| `step-04-three-deliverables/start/rosas-decisions.md` | Waiting until Ben confirms with the customer |
| `step-09-month-end-setup/work/month-end/corrections.csv` | Pays INV-4220, confirmed by Ben by phone, 2026-11-02 |
| `step-09-month-end-setup/work/month-end/october-report.md` | Still listed as "no exact match" |
| `step-15-operating-rhythm/work/split-run/job-1-matching/matches.csv`, `matches.md`, `record.md` | Still unallocated |

### INV-4199 (Brickyard Bistro, 1,084.06, disputed)

| File | What it holds |
|---|---|
| `copperleaf/emails/02-brickyard-dispute.md` (also in `copperleaf/emails.zip`) | The customer's reason for the dispute |
| `copperleaf/invoices.csv` | Status "Disputed" |
| `step-02-three-deliverables/work/claude/figures.csv` | Marked disputed, 33 days |
| `step-02-three-deliverables/work/my-checks.md` | On its own disputed line |
| `step-03-behind-the-screen/work/reminder-list-run-1.md` | Reminders stopped |
| `step-05-behind-the-screen/start/figures.csv` | Marked disputed |
| `step-05-overnight-client-job/work/statement-pack/C004-brickyard-bistro.md`, `index.md` | In dispute, no reminder drafted |
| `step-09-month-end-setup/work/month-end/october-report.md` | Listed as disputed |
| `step-11-ai-fluency/work/reminder-list.md` | Reminders stopped |
| `step-13-chatbots-to-ai-workers/work/briefs/02-overdue.md`, `05-note-for-rosa.md`; `work/ladder.md` | Left out of overdue, or used as the dispute example |
| `step-15-operating-rhythm/work/one-line-run.md` | Left out of every reminder |
| `step-15-operating-rhythm/work/split-run/job-1-matching/matches.md`, `job-5-emails/email-list.md` | Not touched by matching; the email is listed |

No dispute log file was found, although `role-contract.md` section 2 asks for one. Bootcamp instructions and notes that mention these numbers are not listed.

## DSoR: what stands in for it today

**What the Worker acts through:** the app's file and code tools, through the desktop app, on the local `learn-ai-at-work` folder. No connection to a bank or a live accounting system was used.

**Seen in this chat on 16 December 2026:**
- Gmail, Google Calendar and Google Drive are not connected.
- Browser and computer-control tools are available to the session, although the contract says the Worker has none. They were not used.
- Folder access was approved by the learner, and it covers the whole `learn-ai-at-work` folder, not only `work/`.
- A file tool on the computer is also allowed into the wider `Desktop\ai-at-work` folder.

**Checks before an action:**

| Check | What kind it is |
|---|---|
| Project instructions and the role contract (never send, never change `copperleaf/`) | Instructions, not locks |
| The app's prompt before it reaches a new folder | A permission, but it does not check the business rule |
| The learner reads Changes in GitHub Desktop before committing | Review after the write, not before it |
| Rosa reads and releases customer messages | A process outside the Worker; no system here records it |

**Of chapter 4.5's six checks** (who is asking, whose authority, which rules, whether a person must approve, what the systems show now, whether it already happened), none is enforced by a system for this Worker, and there is no record per action. The Worker has no identity of its own.

