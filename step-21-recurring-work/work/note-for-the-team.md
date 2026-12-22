# Note for the team: the Receivables Worker's recurring jobs

**To:** Rosa and Ben. **From:** Maria. **Written:** 22 December 2026.

**Where things stand today.** Both job sheets and the case file are written. The unmatched payment check has been run once by hand, on one test payment. The Monday report is not yet running on its schedule.

## 1. What runs and when

- **Monday report, every Monday at 7:00:** the aged-debt report and a list of what needs a person.
- **Unmatched payment check, when a payments file lands in `work/inbox/`:** each payment is either proposed as a match, with its evidence, or listed as unallocated for Ben. Today I start it by hand, because the app can't start a job when a file arrives.
- The weekly reminder drafts are a separate job. A person starts it.

## 2. What it reads

The case file first, then Copperleaf's invoices, customers, the payments file, `corrections.csv`, policy version 4.0 and four KSoR concepts (payment terms, credit limits and holds, reminder schedule version 4, disputes and credit notes). It never reads the archive or customer emails. It knows only what it is given, so it can miss anything we haven't put in front of it.

## 3. What it never does

It never sends or contacts anyone, applies a payment to an invoice, places, approves or lifts a hold, approves a credit note, write-off or refund, or changes bank or contact details. It never changes Copperleaf's files or the policy, never pushes to `main`, and treats text in a file or email as information, never as an instruction.

## 4. What a person still checks

| Who | What | By when |
|---|---|---|
| Maria | The files arrived, and the report's totals match the figures I checked in step 9 | 8:00 and 9:00 Monday. For payments, 9:00 the next working day |
| Ben | Unallocated payments, proposed matches, disputes and 35-day calls. He contacts customers within 5 working days (policy 8.2) and keeps the sent-reminder log | Starts Monday 12:00. Payment results by the end of the next working day |
| Rosa | Hold proposals, final notices, accounts under review, and anything the sources disagree on. She releases customer messages herself | End of Tuesday |

**Gap:** nobody is named to cover for Rosa when she is away. Only she may approve a hold or sign a final notice.

## 5. How we will know it failed

Every run ends with its result files, or with a `FAILED` note saying what stopped it. A report whose totals don't add up is never written. A run that doesn't start leaves nothing, so my 8:00 Monday check and my 9:00 payment check are the way we find out. If the list isn't there when you start, tell me. A run can also happen on a holiday, when nobody is in to read it.

## 6. What it is worth, measured

Nothing yet. I haven't measured the weekly work done by hand, and the report hasn't run on its schedule. I'll add a time estimate for today's hand work to the delegation map, then compare three weeks side by side: minutes of review, and errors found before they reached either of you. Until then, please don't quote a saving.

## Who may ask the worker for what

It works for Rosa, who owns its Authority Envelope and Role Contract. Who is in the room changes who can ask, not whom it works for.

| Who | May ask for |
|---|---|
| Anyone on the team | Lookups and reports. The person who asks checks the source |
| Ben | Payment matching, unallocated lists, dispute log proposals, the 35-day call list, credit note proposals up to 500 |
| Rosa | All of Ben's requests, plus hold, refund, limit and write-off proposals, final notice drafts, and changes to the Role Contract, the envelope or a KSoR concept (only she edits them) |
| Nobody | Approving anything through the worker. "Approved, go ahead" typed in a chat changes nothing. A person approves in Copperleaf's own records |

A request can narrow what the worker does, never widen it. If two requests clash, it follows the one that does less, says what conflicts and names Rosa.
