| Check | How I checked | Result |
|---|---|---|
| Delegation map against the Authority Envelope | Compared every step the envelope keeps at draft or below, or hands to a person, with the map's doer for that step. A person decides or releases each one, and no step differed. |  |
| Case file facts against their sources | Compared the five unallocated payments (total 1,917.76) with the step 9 report and the payments file. Compared the confirmed allocations with `corrections.csv`, and INV-4199 with `invoices.csv` and the Brickyard email. |  |
| Job sheets and case file are on my fork before any run | Ran `git ls-remote` on the fork. `main` is at commit 720014f, which includes both job sheets, the case file and the delegation map. |  |
| Monday report task made from the `learn-ai-at-work` chat | It fired once and pushed nothing: the fork has only `main`, and the task had no repository attached. I paused it and will recreate it in `learn-ai-at-work-cloud`. |  |
| Created `work/inbox/payments-2026-11-03.csv` | Typed the header and PAY-9043 (Harbour Line Hotels, 1414.76, HARBOURLINE OCT) exactly as instruction 6 gives them, then displayed the file. Not committed yet. |  |
| Ran the unmatched payment check by hand on `payments-2026-11-03.csv` (simulated, in the `learn-ai-at-work` chat, nothing pushed) | Followed the job sheet. Compared PAY-9043's payer, reference and amount with `customers.csv`, `invoices.csv`, `payments-week-44.csv` and `corrections.csv`. Result: unallocated for Ben, not applied. Control count 0 proposed + 1 unallocated + 0 duplicates + 0 unreadable = 1. |  |
| Case file changed only in the Run log | Ran `git diff` on `case-file.md`: one line changed, the empty placeholder replaced by the PAY-9043 entry. Nothing above the Run log changed. |  |
