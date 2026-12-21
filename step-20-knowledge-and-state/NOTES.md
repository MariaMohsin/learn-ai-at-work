# Step 20 notes: Knowledge and state

Route: Core path
Hours: in class ___ · at home ___ · total ___

## Which wrong answer would have done the most harm, and what now stops it

The Lantern Room's limit. This is my own judgment. The limit decides whether an order is delivered on credit, and the only valid source is `customers.csv` (Credit limits and holds v1, section 3.2). A confident guess that was too high could lead someone to deliver orders the customer shouldn't get on credit, and Copperleaf would carry that exposure. A guess at payment terms is the runner-up, since 45 days is the old figure and a chat working from general knowledge would likely say it. That error would be easier to catch, because customers were told 30 days in writing (Payment terms v1, section 2.2).

What stops it: the project answers only from the five approved concepts, cites the concept and version, and otherwise says "The record does not say" and points to Rosa. In my test it did this for the cash-discount question and for The Lantern Room's limit. This is an instruction, not a technical lock, and the concepts are marked stale after February 2027.

## A prompt I changed before pasting it, and why

I changed none.

## Repeating it in ChatGPT

I did not repeat it in ChatGPT.

## Check yourself (on my own, without AI)

I have not taken the Check yourself round yet. The table stays blank until I do.

| Exam domain | My score | Sections I will re-read (any domain under 70 percent) |
| --- | --- | --- |
| 1. Task definition and prompting | Not attempted |  |
| 2. Output evaluation and quality control | Not attempted |  |
| 3. Capability, model and context selection | Not attempted |  |
| 4. Workflow design and integration | Not attempted |  |
| 5. Configuration and knowledge management | Not attempted |  |
| 6. Responsible use, data protection and governance | Not attempted |  |

## Reflection

- What I learned: What this step showed is that a project loaded with the right concepts can say "The record does not say" and name Rosa, where a chat with no files might have guessed. The Lantern Room's credit limit and the cash discount were the clearest cases, because the rules point to `customers.csv` and nowhere else. I also saw that this protection depends on an instruction and on the concepts staying current, so someone still has to check the answers.
- What was hard, and how I got past it: I found it difficult to understand the difference between KSoR, SSoR, DSoR, and memory. I got past this by studying their roles one by one and practising scenario-based questions.
- What I will learn next on my own: I want to learn more about Knowledge System of Record (KSoR), especially how to identify the correct source, verify information, and keep knowledge up to date. I will practise by applying these concepts to real-world AI agent projects.
