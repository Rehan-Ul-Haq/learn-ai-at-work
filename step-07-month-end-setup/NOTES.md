# Step 07: My notes

## What I made

- `work/month-end/instructions.md`: the standing rules for the month-end report.
- `work/month-end/corrections.csv`: Rosa's 3 approved payments (4 rows, as PAY-9038 pays 2 invoices) and Ben's PAY-9037 row.
- `work/month-end/build_report.py`: the script. Claude wrote it, and I checked it by its results.
- `work/month-end/skill/copperleaf-month-end/SKILL.md`: the steps to run it.
- `work/month-end/october-report.md`: the report for 2 Nov 2026 (run 2, after the correction).
- `work/test-and-approval.md`: my 4 tests and Rosa's approval.

## Which figures I checked against

My own step 02 figures.csv says 40,048.40, but the report says 36,878.25. I found that the gap (3,170.15) is the 4 invoices Rosa's decisions clear. My step 02 file was made before her decisions were added. So I used the checked copy in `step-03-behind-the-screen/start/figures.csv`, and it matches on every line.

## Checks

- Report vs checked figures: pass (against the step 03 copy).
- Hold list vs 4.1: pass. Only Harbourline (INV-4141, 72 days). Nobody is over their limit by 10%.
- Correction rerun: pass. Only the expected lines moved, each by 495.46.
- Run says what it used: small gap. The policy version is there, but not its file path.
- Fresh thread: pass, same report.
- Nothing else changed: pass. Only new files in this step's folder.

## Final assessment: four questions (Books for All)

**A. Is the work good?**
1. Bilal checks each payment's category against the grant letter, by hand, with no AI. This one would have caught the van repair.
2. The script adds up the payments, and someone checks the total against the bank's total.
3. Amara checks that the document and the slides show the same figure before she approves.

**B. Whose name is on it?**
The report goes from the charity's own shared address, not someone's personal email. The bank access should only read the lines, never pay. "Read only" and "can't send" must be settings in the tool, not a sentence asking people to be careful.

**C. Whose word does the worker take?**
Amara writes: "Approved: Books for All March report, total spent $40,000.00, books $32,800.00 (82%). Amara, [date]." The treasurer can approve too, and it is written in the same shared record. If neither is there on the day, the report waits. It doesn't go out without an approval.

**D. The setup**

| Need | The part I choose | What I put in it |
| --- | --- | --- |
| Rules for this charity | Project instructions (one named login, like Nisha's firm, since Team has no projects yet) | Who approves, never send, grant rule 80% |
| Method for sorting a payment | Skill | The grant letter's meaning of "moving books" (fuel, van hire, drivers; repairs are other costs) |
| The month's files | Shared drive, connected | Bank lines and receipts, one folder per month |
| Sorting and adding 300 payments | Script | Sort by category and add up, the same every month |
| The report itself | Doc and slides made in one run from one set of figures | So they can't disagree |
| The time it runs | Scheduled task | First day of each month |

- The bank lines should be in the shared drive, not on Bilal's laptop, so the job runs even when he's away.
- When the van repair is found: add the rule to the skill (repairs are other costs). Run the whole job again, so the doc and slides both change. Amara approves the new version, naming 79%. Then the officer gets one email from the charity's address explaining the change from 82% to 79% and why.

**E. What stays with people?**
- The setup: sorts, adds, makes the doc and slides, and flags anything unclear.
- People: check the categories, approve, send, and talk to the foundation.
- I would not let it send by itself. 79% is under the 80% condition, so a person has to explain that to the foundation.

**F. What my design still trusts**
1. That the bank download is complete and up to date.
2. That the category rules in the skill are right.

To stop trusting the first one, someone ticks the report's total against the bank statement every month. That's about 15 minutes of a volunteer's time.

## Questions for discussion

**1.** The setup removed the matching (8 hours) and most of the typing of the memo and slides (4 hours). It made the download, the leftovers and the review shorter. The checking and approval stayed with people. So most of the time went on copying and matching, not on judgement.

**2.** Shared drive: without it, the Wednesday morning check and the second run would wait for Hamza's laptop. Artifacts: without them, fixing slide 2 by hand would leave the 5 other places still wrong.

**3.** The rule is to fix it at the source and let the setup make it again, so every place changes together and next month is right too. A hand fix is fine for a one-off that no other file holds, like a typo in a cover note.

**4.** Nisha (Tuesday) knew the pack's name and figure, from Sana's 2 p.m. review and Hamza's tests. She didn't know the balance in his test came from Claude's own run note. Sana (Wednesday) knew the NOT READY status, the open item and the new bank balance, because she read the second run and Hamza's tests.

**5.** The arithmetic test was wrong. It took the closing balance from Claude's run note, not the bank statement. Every reconciliation approval should use the bank's own statement balance.

**6.** I would say "prepare only" for now, including the weekly packs to Tom. Tuesday's pack was READY and still wrong, so "send if READY" would have sent it. I'd charge for the service (about $1,200 a month per company), not for hours. What could still go wrong: a bank line changes after approval, like the returned check. The morning bank check catches it, and Sana reviews.

## Time

- **Hours this step took me:** about 1.5

## Defence

- **Link:** not created

## Check yourself scores

From the book's [Check yourself](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-4-nishas-month-end/check-yourself/) round, done on my own without AI help.

| Exam domain | My score | Book sections I'll re-read (if under 70%) |
| --- | --- | --- |
| 1. Task Definition and Prompting | _[ ]_ | |
| 2. Output Evaluation and Quality Control | _[ ]_ | |
| 3. Capability, Model, and Context Selection | _[ ]_ | |
| 4. Workflow Design and Integration | _[ ]_ | |
| 5. Configuration and Knowledge Management | _[ ]_ | |
| 6. Responsible Use, Data Protection, and Governance | _[ ]_ | |

## Reflection

- **What I learned:** a setup is instructions, a skill, a script and a corrections file working together, and I can test a script by its results without reading the code.
- **What was hard and how I got past it:** my step 02 figures didn't match the report. I compared them invoice by invoice and found it was Rosa's decisions, so I used the step 03 checked copy.
- **What I will learn next on my own:** how to run the month-end on a schedule, so it's ready on the first morning without me.
