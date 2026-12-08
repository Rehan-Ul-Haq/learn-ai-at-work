# Step 03: My notes

## What I made

- `work/desk-sheet.md`: where the work runs, what it can reach, what it may never do, and who signs.
- `work/reminder-list-run-1.md`: the draft reminder list, made by a scheduled run.
- `work/run-check.md`: the lock test and every check.

Every check in Check it is done.

## Where the scheduled task runs

I created the scheduled task on my Mac, not in the Claude project. My project works on a folder on my own computer, and a project task runs in the cloud, where it can't reach that folder. So the task lives under **Scheduled** in Claude Desktop's main sidebar, not in the project's Scheduled panel. It runs daily at 7:20 PM Pakistan time, only while Claude Desktop is open and my Mac is awake. Its first run was at 7:25 PM on 8 December 2026.

## What the scheduled run remembered and what it didn't

- **It remembered** only what was in its instruction and in the files saved in my folder. That's why the instruction had to say everything: the folder, the files, the date, the policy section and "draft only".
- **It didn't remember** anything from my conversations. For example, it didn't know that Step 02 had already applied last week's matched payments, so it wrongly wrote that `figures.csv` doesn't include them. It also had no record of which reminders were already sent, so it could only say which stage each invoice has reached.
- Each daily run starts fresh and overwrites `reminder-list-run-1.md`, so only the latest list is kept.

## An issue in the step's answer key

The run and Step 03's answer key agree on 12 of 13 invoices. The key leaves out INV-4197 (Westgate, 36 days overdue), because it treats Westgate's PAY-9038 as applied. But PAY-9038 is a "needs a person" payment, and Step 02's brief says to leave those unapplied. So INV-4197 is still open, and my run is right to list it at the 35-day stage and hold it until the payment is checked. The key gives this kind of note only for Riverside's INV-4220. Details are in `work/run-check.md`.

## The optional ChatGPT part

Not done.

## Time

- **Hours this step took me:** 2

## Practice questions

I answered all ten of this step's practice questions on my own and got **10 out of 10**.

## Check yourself scores

From the book's [Check yourself](https://agentfactory.panaversity.org/claude-and-chatgpt-2/behind-the-screen/check-yourself/) round, done on my own without AI help. **Not done yet.**

| Exam domain | My score | Book sections I'll re-read (if under 70%) |
| --- | --- | --- |
| 1. Task Definition and Prompting | | |
| 2. Output Evaluation and Quality Control | | |
| 3. Capability, Model, and Context Selection | | |
| 4. Workflow Design and Integration | | |
| 5. Configuration and Knowledge Management | | |
| 6. Responsible Use, Data Protection, and Governance | | |

## Reflection

- **What I learned:** when my environment is my local computer, scheduled tasks are created on my Mac, not in the project, because a project task can't reach my local folder. I also learned that a rule like "never email a customer" is an instruction, not a lock, so I still check every change myself.
- **What was hard and how I got past it:** scheduling the task was hard. It didn't show in the project's Scheduled panel, and I found out it was on my Mac instead, under Scheduled in Claude Desktop's main sidebar.
- **What I will learn next on my own:** try the same scheduled task in a cloud environment, and see what it can reach and what it remembers.
