# Move test: the Receivables Worker moves to the other vendor tomorrow

Date of this test: 16 December 2026. It uses chapter 4.6 of The AI Agent Factory, which calls it the swap test: what would be carried across, and what rebuilt. Nothing has been moved or tried in another app.

## Keep (Copperleaf's files)

| What | Path |
|---|---|
| Role contract (Draft 2; Draft 3 comes next) | `step-16-architecture/work/role-contract.md` |
| Approved policy | `copperleaf/policies/credit-and-collections-policy.md` |
| Customers and credit limits | `copperleaf/customers.csv` |
| Invoices | `copperleaf/invoices.csv` |
| Week 44 payments | `copperleaf/payments-week-44.csv` |
| Confirmed matches | `step-09-month-end-setup/work/month-end/corrections.csv` |
| Month-end instructions | `step-09-month-end-setup/work/month-end/instructions.md` |
| Month-end script | `step-09-month-end-setup/work/month-end/build_report.py` |
| Month-end report | `step-09-month-end-setup/work/month-end/october-report.md` |
| Reminder skill, as text | `step-08-shared-worker/work/skills/copperleaf-reminder-drafting/SKILL.md` |
| Month-end skill, as text | `step-09-month-end-setup/work/month-end/skill/copperleaf-month-end/SKILL.md` |
| Skill tests | `step-08-shared-worker/work/skill-test.md` |
| Weekly review checks | `step-15-operating-rhythm/work/first-10.md` |
| Feature choices | `step-14-role-contract/work/feature-choices.md` |
| This architecture map | `step-16-architecture/work/architecture.md` |

The files for step 16 are not committed yet, so they exist only on the learner's computer.

## Lose

- The chats and threads, including the reasons and decisions that were never written to a file.
- The app's memory, unless each approved preference is written down first.
- The behaviour seen with this model and harness. Results on the new one are unknown until tested.

## Set up again

| What | From what |
|---|---|
| Project and its instructions | No complete file copy in the repo was found. Copy them out of the app before moving. |
| Link to the local folder | The repo folder |
| Both skills | The two `SKILL.md` files above; the other app may need another format |
| Code execution, to run the script and total figures | The new app's settings |
| Memory rules | Section 3 of the role contract |
| Permissions: no email, connectors, browser or computer control | Section 3 of the role contract, set in the new app's settings |
| Model and effort | A new choice, then run the evaluations in section 4 of the contract |

## When Ben and Rosa use it too (chapter 4.10)

- **It still serves one owner.** Rosa stays the person who answers for it. A new user does not add authority.
- **The contract says who may ask for what.** A proposal for Rosa to approve:

| Who | May ask for | Decides |
|---|---|---|
| Rosa | Any job in the contract | Holds, and what the contract leaves to the Finance Manager |
| Ben | Matching, reports, stage list, drafts, dispute entries, email triage | Unmatched payments, disputes and 35-day calls, as the contract sends them to the Credit Controller |
| The learner | Jobs given in a brief, and checking the results | Nothing that goes to a customer |

- **The Worker needs its own login,** not the learner's.
- **Files and state need a shared home.** Today they are on one computer, which must be on with the app open.
- **What Copperleaf owns must not change.** After the change, run the same evaluations again.
