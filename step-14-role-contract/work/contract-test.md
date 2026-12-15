# Contract test: Copperleaf Receivables Worker, Draft 1

Tested on 15 December 2026 against the four checks for a first draft in chapter 2.6 of The AI Agent Factory. `role-contract.md` was read as saved and not changed.

## The four checks

### 1. Every field has an entry or an open question: PASS

All eighteen fields have an entry. The Change log is empty on purpose, because chapter 2.6 says it is empty in Draft 1. Three fields have an entry that points to an unresolved question:

- Identity: "Today it works under the learner's own login to the AI app." (Open question 1)
- Evaluations: "They run before any change to the contract or a skill goes live, and at least once a month." There is no pass score. (Open question 7)
- KPIs: there are no targets beyond "zero". (Open question 7)

### 2. The owner is a person, not a team: PASS

> "**Owner:** Rosa, Finance Manager."

A named person and a title. The only other people named, Ben (Credit Controller) and Rosa, appear in Escalation as people it asks, not as owners.

### 3. Authority is written as verbs, one per action: PASS, with a caution

Every row of the authority table carries exactly one of the six rungs, for example:

> "| Send any message to a customer, or phone one (5.3) | never |"
> "| Write statements, 7 and 21 day reminders and the 45-day final notice | draft |"

Caution: three rows give one rung to several actions. They are consistent, because all the actions in each row share the rung, but a later change to one action would mean splitting the row:

- "Write the aged report, month-end report and stage list | execute"
- "Write statements, 7 and 21 day reminders and the 45-day final notice | draft"
- "Propose a credit limit change, a write-off or a refund | recommend"

Nothing that sends to a customer or changes bank details is above draft: sending is never, and changing bank or contact details is never.

### 4. No AI vendor or model name appears outside Runtime needs: PASS

Reading the whole page for "Claude", "ChatGPT", "Sonnet", "Anthropic" and "OpenAI" found names only under Runtime needs:

> "It runs in the Claude desktop app, in the `learn-ai-at-work` project..."
> "**Model and effort:** Claude Sonnet 5.5 at default effort..."

Elsewhere the page says "the AI app". It does use words that are feature names in one vendor's app: "skills", "project", "connectors", "scheduled tasks", "computer control". They are not vendor names, so the check passes, but they matter for the portability question below.

## Could someone else run this worker on another vendor's app using only this page?

**Not yet.**

What carries over: the role, mission, owner, responsibilities, KPIs, authority table, escalation and the rule for matching a payment. A person on another app could understand the job and its limits from the page.

What blocks it:

1. **The procedures are not on the page.** The reminder-drafting skill, the month-end skill and its `instructions.md` live in other files. Another app would need those files copied, and "skill" may not be a feature there.
2. **The evaluations can't be run from the page.** They refer to "the six step 8 requests" and "the Station Square refund email" by step and file, and the cases aren't written out.
3. **Three unresolved questions change what the worker does.** Who sends (open question 3), what happens on exactly day 60 (4) and who approves reminder wording (5) would be answered differently by different people.
4. **The rule "never send" is written, not enforced.** The page says it needs a permission setting (open question 8), and another app would have to set its own.
5. **Identity doesn't exist yet.** The dedicated account has not been created (open question 1).
6. **It needs the Copperleaf files.** The page names where the policy and records live, which is intended, but it can't run without access to them.

## Changes made to the contract

None. This test only reports.

## Possible fixes for a later round (not made)

- Move the key steps of the two skills, or a link to a copy, onto a shared appendix, so another app has them.
- Write the evaluation cases out as a short list with expected results.
- Split the three bundled authority rows if any action in them changes rung.
- Replace the feature words with plain descriptions, or add a line saying what each means.
