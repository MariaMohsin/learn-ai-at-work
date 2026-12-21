# Project setup: one change, every copy (practice)

Practice only: Copperleaf's policy (version 4.0, section 5.1) has not changed. The friendly reminder stays at 7 days.

## Versions of `reminder-schedule.md`

| File | Version | Friendly reminder | Status |
| --- | --- | --- | --- |
| `ksor/reminder-schedule.md` | 2 | 7 days | deprecated, points to `reminder-schedule-v3.md` |
| `ksor/reminder-schedule-v3.md` | 3 | 10 days | deprecated, points to `reminder-schedule-v4.md` |
| `ksor/reminder-schedule-v4.md` | 4 | 7 days | stable |

Each approval line reads "Rosa, Finance Manager, 21 December 2026", written at Maria's request. Version 4 is the version to serve.

## Copies that hold the reminder days

| Copy | Where | Line that holds the days | Refreshed? |
| --- | --- | --- | --- |
| The concept | `ksor/reminder-schedule-v4.md` | "7 days overdue: friendly reminder email" | yes, in the repo |
| The step 8 skill | `step-08-shared-worker/work/skills/copperleaf-reminder-drafting/SKILL.md` and its `.zip` | table rows "under 7" and "7 to 20" | not changed (the rule is back to 7) |
| The project's knowledge | the Claude project | to be quoted and found with Ctrl+F | to be filled in by Maria |
| The project instructions | the Claude project | to be quoted and found with Ctrl+F | to be filled in by Maria |
| The step 2 summary | not in the repo (`step-02-markdown/` has only its README) | to be found by Maria | to be filled in by Maria |

If the rule had stayed at 10 days, the skill's "under 7" and "7 to 20" rows would have needed "under 10" and "10 to 20", and its `.zip` would have needed rebuilding.

## Still to do by hand

- Replace the project's knowledge copy with version 3, ask one question (for example "On which day is the friendly reminder sent?"), then replace it with version 4.
- Record the answers and the Ctrl+F results in `my-checks.md` with `Log:`.
