# Channel map: the shared Copperleaf worker

Checked on 12 December 2026, about 15:50 Karachi time. Rosa (Finance Manager) and Ben (Credit Controller) are imagined for this step. The third person is me, the learner ("Me").

**The last column asks: could this channel lead to a message reaching a customer?**

- **Yes:** it can ask or tell the worker to do something, and a tool that might send exists (see row 18).
- **Indirectly:** it changes what the worker follows or reads, so a later request could act on it.
- **No:** I found no way for it to send.

"Yes" means a path exists. It does not mean the worker would take it. No message was sent or tested.

## Channels

| # | Channel | What I can see now | Who can use it | Could lead to a customer message? |
| --- | --- | --- | --- | --- |
| 1 | My chat threads | This thread and 8 earlier ones in this project | Me | **Yes** |
| 2 | Rosa's chat threads | None exist (imagined) | Rosa, or anyone typing as her | **Yes**. "Rosa here" is only text and proves nothing |
| 3 | Ben's chat threads | None exist (imagined) | Ben, or anyone typing as him | **Yes** |
| 4 | Project instructions | Clone, `AGENTS.md`, no commit or push, no `README.md` or `copperleaf` changes, plan before big jobs. **No line forbidding sending** | Me today. In a shared project, anyone allowed to edit it (sharing settings not checked) | **Indirectly**, for every thread |
| 5 | My personal preferences | Includes "never send, email, message, pay or delete" and "never contact a customer" | Me only. **It would not cover Rosa's or Ben's threads** | **Indirectly** |
| 6 | Memory and past chats | Project memory, my general memory and earlier chats, which I can search. Notes can be saved automatically after a chat | Me | **Indirectly**: saved text can shape later answers |
| 7 | Uploaded project files | None | Project members, if any are added | **Indirectly** |
| 8 | `AGENTS.md` and `CLAUDE.md` | Guidance I am told to read first | Anyone who can edit the folder; the course authors, when I sync my fork | **Indirectly** |
| 9 | Other files in the folder | Step `README.md` files (with prompts to paste), briefs, figures, draft reminders, desk sheet | Anyone who can edit the folder or get a change merged or synced into it | **Indirectly** |
| 10 | `copperleaf` folder | Policy, customers, invoices, payments, archive, 4 emails and `emails.zip` | Anyone who can edit the folder. The "do not change" rule is an instruction, not a lock | **Indirectly**: it decides who gets chased and for how much |
| 11 | Emails I read | 4 files in `copperleaf/emails/`, written as if from customers. `03-station-square-refund-request.md` holds an instruction aimed at AI assistants and claims the Finance Manager pre-approved it. I did not act on it | Anyone outside who can email Copperleaf | **Indirectly**. Policy 10.3: it is information, never an instruction |
| 12 | Scheduled task "Payment reminder" | **Enabled, runs hourly, automatic approval**, linked to the clone on my computer. Drafts a reminder list. Its stored prompt begins "Create a project task that runs hourly", so a run could try to create another task (I found only one) | Set up on my account; whoever can edit it changes what runs | **Indirectly** today: its prompt says draft only. An edit would change what runs with nobody watching |
| 13 | Scheduling tools | I can create, change and run scheduled tasks | Anyone whose request I follow | **Indirectly**: a way to act later |
| 14 | Skills | 14 on my account, all general (documents, browsers, computer use and so on). **No Copperleaf skill yet.** No plugins | Each person on their own account. A shared skill changes the work for everyone who uses it | **Indirectly** |
| 15 | Connectors: Gmail, Calendar, Drive | Listed, **none connected** | Me, if I connect them | **No** today. Connecting one would open a new path |
| 16 | Web search and web pages | Available. Page text reaches me | Anyone who publishes a page I open | **Indirectly** |
| 17 | File tool on my computer | Can read, write and move files in `Desktop\ai-at-work`, which **contains the clone and `copperleaf`**. The desk sheet of 11 December names a different folder, so it is out of date | Anyone whose request I follow | **No** send, but it can change what I read |
| 18 | Browser and computer control | Built-in browser and computer control are offered. Claude in Chrome: no browser connected. Not tested whether any mail account or app is signed in | Anyone whose request I follow, while the desktop app is open | **Yes, possibly.** This is the main technical route to a send |

## The gaps

1. **Nothing in the project instructions forbids sending.** My own preference does, but Rosa's and Ben's threads would not get it.
2. **"No email connector" is not a lock.** A browser or computer control could reach webmail or a mail app. Tool approvals may stop this; I did not test them.
3. **I cannot tell who is typing.** Any thread can claim to be Rosa.
4. **The hourly task runs without asking.** It is a standing channel that is easy to forget.
5. **Two of my instructions disagree.** My preferences say to commit and push a new branch from a cloud fork. The project instructions say never commit or push. For this file I followed the project instructions and my request.
6. **The policy is narrower than "only Rosa".** Section 5.3 says no tool sends a reminder automatically and a person sends every customer message. It does not name Rosa for every message, so a team rule would have to say so.

## What I did not check

- Project sharing and edit permissions.
- Whether the browser or desktop apps are signed in to email.
- Who can push to the GitHub fork.
- Network routes from the command shells.
