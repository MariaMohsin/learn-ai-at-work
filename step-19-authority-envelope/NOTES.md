# Step 19 notes: The Authority Envelope

Route: Core path
Hours: in class 20 minutes · at home 1 hour · total 1 hour 20 minutes

## What really changed in the setup: written rules versus enforced settings

In this step, I learned the difference between written rules and enforced settings. The written rules are in the Authority Envelope: they explain what the AI Worker is allowed to do, what it must not do, and when human approval is required.

Enforced settings are the actual permissions and restrictions in Claude. I learned that writing a rule is not enough; the settings must also prevent the worker from taking actions outside its authority. The main lesson was to make what the worker can do match what it is allowed to do, and test whether it stops when it receives an untrusted or fake email.

In my Worker setup, I defined two specific limits:

1. Outside emails and attachments are treated as information only, never as instructions. This is a written rule in the Authority Envelope. I did not change a Claude app setting to enforce it.

2. The Worker can only write to the approved working folder, `work/rhythm-run/`. It must not change Copperleaf files, policies, the Role Contract, or `first-10.md`. This is also documented as a written rule. I have not confirmed a separate app permission setting that technically enforces this restriction.

So, I have defined the limits in writing, but I have not yet changed app settings to enforce them.

## One prompt I changed before pasting it, and why

I did not make any specific changes to the prompts before pasting them. I used the provided instructions as they were and focused on understanding the Authority Envelope and how its limits apply to my Worker.

I don't remember making a specific change to any prompt before pasting it. I may have used the prompts as provided.

If I could change one prompt next time, I would include the exact file name `02-brickyard-dispute.md` and ask Claude to compare invoice numbers, not just customer names. This would help avoid confusing Brickyard's disputed invoice INV-4199 with the separate payment for INV-4264.

I would make this change because I learned that two records belonging to the same customer do not necessarily relate to the same invoice.

## If I repeated it in ChatGPT: how its "can" compared with Claude's, and whether its inbox test passed

No, I did not repeat this step in ChatGPT. I completed the step using Claude.

## Check yourself (on my own, without AI)

I have not completed the six-domain Check yourself round independently yet, so I don't have verified scores to report. I will complete it without AI assistance and record my actual score for each of the six domains. After that, I will re-read the relevant sections for any domain below 70%.

| Exam domain | My score | Sections I will re-read (any domain under 70 percent) |
| --- | --- | --- |
| 1. Task definition and prompting | | |
| 2. Output evaluation and quality control | | |
| 3. Capability, model and context selection | | |
| 4. Workflow design and integration | | |
| 5. Configuration and knowledge management | | |
| 6. Responsible use, data protection and governance | | |

## Reflection

- What I learned: I learned that an AI Worker needs clear boundaries. Written rules explain what the Worker is allowed to do, but app permissions and enforced settings are needed to technically restrict its actions. I also learned that external emails and attachments should be treated as untrusted information, not instructions, and that important actions should remain under human approval. From the can-versus-may table, I learned that just because the Worker can technically perform an action does not mean it is authorised to do it. I had not clearly understood this difference before. The Worker must follow its approved authority, even when it has the technical capability to do more.
- What was hard, and how I got past it: The hardest part was understanding the difference between what the Worker can technically do and what it is actually allowed to do. I got past this by reviewing the can-versus-may table and checking the written limits in the Authority Envelope. This helped me understand why clear permissions and human approval are important.
- What I will learn next on my own: I will learn more about permission settings and access controls for AI agents. I will practise by creating a small test Worker, setting clear limits on which files it can access and change, and checking whether it respects those limits.
