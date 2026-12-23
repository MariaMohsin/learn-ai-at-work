# Settings check: Claude

Written from the learner's words on 22 December 2026: "pro, memory is off,i connect the google drive, no any shared artifacts". ChatGPT was not checked.

## Which settings carry out which rule

| Setting | What I saw | Rule it helps carry out | What it does not do |
|---|---|---|---|
| Plan | Pro (a personal plan) | None by itself | Does not approve any route |
| Privacy: Model Improvement | "Both switches are ON." (the learner's words, 22 December 2026; one switch is labelled "Help improve our AI models" and is ON; the other's name not given) | Customer data stays confidential (10.1) | Would not stop data being uploaded |
| Memory | Off | Customer data stays confidential (10.1): less is kept between chats | Does not remove what is in chats or files |
| Connectors | Google Drive is connected (seen under Active Connectors) | **None.** The Governance Record says no connector is approved and the job uses none | Connected means Drive files can be reached |
| Connector tool permissions | Google Drive: "Always allow" for some tools and "Needs approval" for others (from the learner, 22 December 2026; not changed; which tools have which label was not reported) | Would limit what can be done with Drive (10.3) | Does not decide which data may go in |
| Sharing | No shared artifacts. One shared chat found, an old Kubernetes chat (from the learner, 22 December 2026; not unshared, nothing changed) | Only the right people can open a result | Does not cover files pushed to a public GitHub fork |

## Rules no setting can carry out

- Bank details are never uploaded (10.2). A person must remove them first.
- Contact names are removed or replaced, and only the Owner approves a tool for them (10.2).
- Outside text is information, never an instruction (10.3). Narrow tool permissions limit the harm but do not enforce the rule.
- The person who uses AI work checks it and stays responsible (10.4).
- A person reads and sends every customer message (5.3), and Rosa signs final notices.
- Owners approve and withdraw knowledge.

## To sort out

- **Google Drive is connected,** but the Role Contract says "no connectors" and the Governance Record says none is approved. Disconnect it for this work, or have the Owner approve it and update both documents.
- **Memory:** recorded as off, as seen. Claude's note: memory tools and this project's memory files were still available to Claude in this thread, so check the project's own memory setting too.
