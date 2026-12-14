# ChatGPT briefing review — decisions

**Scope:** “One job, three ways: find the payments that need a person” (the text supplied in chat). The table was duplicated in the message; each unique point is reviewed once.

**Decision key:** Accepted = make the requested review change. Rejected = do not make that change because the flag is unsupported, too broad, or already adequately qualified.

## 1. AI-product claims without a date or source

| Review point | Decision | Reason / action |
|---|---|---|
| “The rungs are those of the ladder of interaction in the book's Preface.” needs a date/source. | **Rejected** | A direct source link is already supplied. This is attribution to a book framework, not a claim about a named product's current features. A publication/access date could be added for citation hygiene, but the statement is not unsourced. |
| “Agent: I hand over a task and get a finished output.” is a general AI capability claim. | **Accepted** | Keep it explicitly as the book's conceptual definition, not a guarantee about a particular product. Add/retain attribution to the ladder source beside the definition. |
| “AI Worker: I hand over a role and get recurring results, with evidence.” suggests recurring AI capability without product evidence. | **Accepted** | Make clear this is the book's conceptual description of a rung, not a demonstrated product capability. Preserve the sentence that the worker is not running. |

## 2. Sentences / wording that may be unclear to a non-technical owner

| Review point | Decision | Reason / action |
|---|---|---|
| “The rungs are those of the ladder of interaction...” | **Accepted** | “Rungs” and “ladder” are metaphorical framework terms; identify them as the book's framework, not Copperleaf terminology. |
| “Chatbot: I hand over a message and get a reply.” — “hand over” is abstract. | **Rejected** | In this short definition, “hand over a message” is understandable enough and does not materially obstruct comprehension. |
| File paths and “section 8 of the policy” in the task prompt. | **Accepted** | Keep the exact prompt as evidence of what was entered, but visually distinguish file names / policy references from ordinary business prose or explain them in a note. Do not alter the quoted prompt. |
| “A list of 7 of the 42 payments...” — unclear what qualifies as needing a person. | **Accepted** | The result needs a traceable definition or pointer to the rule used to classify payments. |
| “PAY-9038 ... was noted as left off.” | **Accepted** | Explain why it was left off or explicitly label the reason as unknown; otherwise the owner cannot interpret the exception. |
| “A part payment (PAY-9035) ... because section 8 does not cover it.” | **Accepted** | The exception is useful, but the owner needs the practical meaning of “part payment” and the policy gap made clear. Preserve that it was left for human judgement. |
| “Agent: I hand over a task and get a finished output.” | **Accepted** | “Agent” and “finished output” are framework jargon; ensure the definition is clearly attributed and does not imply error-free completion. |
| The long quoted prompt asking how a standing responsibility would work. | **Rejected** | It is a verbatim record of the prompt, not owner-facing explanatory prose. Do not rewrite historical evidence. |
| “It starts each Monday when the payments file arrives...” | **Accepted** | The sentence can sound like an active process. Keep the nearby “description only; nothing was set up” qualification prominent and make the proposed / hypothetical status unmistakable. |
| “It may match, list and draft; may not send, move money, change records or guess.” | **Accepted** | Distinguish stated operating rules from technically enforced permissions. The briefing should not imply that a written instruction alone blocks actions. |
| “AI Worker: I hand over a role and get recurring results, with evidence.” | **Accepted** | “AI Worker” and “recurring results” may imply a live autonomous system. Label this as a proposed model only; retain “the worker is not running.” |

## 3. Claims / implications that exceed the evidence

| Review point | Decision | Reason / action |
|---|---|---|
| “A list of 7 of the 42 payments, each with its reason and a contact-by date.” lacks accuracy evidence. | **Accepted** | Treat this as a report of one output, not proof of correctness. Add a pointer to the source output / files and state that accuracy has not yet been independently established, if that is true. |
| The seven selections are not shown to be correct. | **Accepted** | Do not imply the result is validated unless it has been checked against the source files and policy. |
| The contact-by dates are not shown to be supported by policy. | **Accepted** | Add evidence or qualify the dates as suggested outputs awaiting human verification. |
| “PAY-9038 ... was noted as left off” does not explain why. | **Accepted** | Record the reason if known; otherwise state that the reason was not established. Do not invent an explanation. |
| The PAY-9035 example does not prove consistent handling of policy gaps. | **Accepted** | Keep it as a single observed example only; do not generalize from it. |
| “AI Worker ... recurring results, with evidence” overstates demonstrated capability. | **Accepted** | Mark as conceptual / proposed. The row itself says no worker is running; preserve that qualification. |
| “It starts each Monday when the payments file arrives” sounds implemented. | **Accepted** | Explicitly frame it as the proposed design described by the AI, not an actual trigger. |
| “Ben checks it and it answers to Rosa” is not evidence of enforced accountability. | **Accepted** | Describe these as proposed human responsibilities, not technical controls or an operating governance process. |

## 4. Changes approved for the briefing

1. Preserve the quoted prompts and the exact output report as historical evidence; do not silently edit what was typed or what came back.
2. Keep the chatbot row marked as not performed and incomplete. Do not fabricate a chatbot example or result.
3. Attribute “Agent” and “AI Worker” to the book's ladder framework and make clear these are conceptual categories, not product guarantees.
4. Make the standing-responsibility row unmistakably hypothetical. Preserve the explicit statement that nothing was set up and the worker is not running.
5. Distinguish written instructions (“may not send...”) from technically enforced permissions. Do not claim a lock or technical restriction unless tested evidence supports it.
6. Add traceability for the 7-of-42 result, the reasons, and contact-by dates. If validation has not been performed, say so rather than implying accuracy.
7. Explain the PAY-9038 omission if the evidence establishes why; otherwise state that the reason is unknown. Do not infer it.
8. Retain PAY-9035 as an example surfaced for human judgement, without claiming that all policy gaps will be identified reliably.
9. Present Ben's and Rosa's roles as proposed review / accountability arrangements, not proven technical controls.
10. Do not add vendor/product feature, price, availability, accuracy, or reliability claims without a dated source or direct test evidence.

## 5. Items that must not be invented

- A chatbot interaction that did not occur in the project thread.
- The reason PAY-9038 was omitted, unless the source files or run record establish it.
- Accuracy rates, success rates, or proof that all 42 payments were classified correctly.
- A running Monday trigger, an active AI Worker, or technically enforced send restrictions.
- Product names, features, prices, dates, or vendor claims not present in the evidence.

**Implementation status:** This file records review decisions and approved edits. The Claude / project workspace was not available from this chat, so no changes to the source briefing or Claude session have been made here.
