# Step 05 brief: overnight statement pack for Copperleaf

This brief is the whole instruction for the job. Work only from it and the files it names, not from anything remembered from earlier chats. (added)

## Outcome

For every Copperleaf customer with an invoice past its due date on Monday 2 November 2026, a statement of the account and, where copperleaf/policies/credit-and-collections-policy.md section 5.1 calls for one, a draft reminder for the highest stage reached, so Rosa can check and sign them in the morning.

A customer whose only overdue invoice is disputed still gets a statement, but no reminder. (added)

## Context

- Open invoices and days overdue are in step-02-three-deliverables/work/claude/figures.csv. The days overdue are already counted to 2 November 2026, so use them as they are. A row with age_band "disputed" is a disputed invoice. (added: last two sentences)
- Customer names and contacts are in copperleaf/customers.csv.
- Use the policy for the schedule, and say which stage and section each reminder follows.
- The stage comes from the oldest overdue invoice that is not disputed. (added)
- A statement lists every open invoice the customer has in figures.csv, overdue or not yet due, with the balance (policy Appendix B). figures.csv has open amounts only, so the statement shows open invoices only. (added)
- Leave disputed invoices out of reminders (6.2), but show them on the statement marked "in dispute".
- The 45-day final notice is signed by the Finance Manager (5.1, 11).
- A hold at 60 days is proposed by the Credit Controller and approved by the Finance Manager (4.3). Where the customer's credit limit is above 10,000, the proposal says the Owner is told the same day (4.3). Policy 4.1 also calls for a hold when the balance is more than 10 percent over the credit limit, so check that too. (added: last two sentences)
- Not every stage is a letter (added):
  - At the 35-day stage the action is a phone call, so draft short call notes for the Credit Controller.
  - At the hold stage, draft the hold proposal for the Finance Manager to approve. It is not a letter to the customer.
- Each draft says who signs or acts under 5.1 and 11. The 7-day and 21-day reminders and the 35-day call are the Credit Controller's. The final notice and the hold approval are the Finance Manager's (Rosa). (added)

## Format

- One Markdown file per customer in step-05-overnight-client-job/work/statement-pack/, named <customer_id>-<short-name>.md, with the statement first and the draft reminder (if any) below it, marked "DRAFT, NOT SENT".
- Each statement shows the customer id and name, the date 2 November 2026, and, for each open invoice, the invoice number, invoice date, due date, amount open, days overdue and status (overdue, not yet due or in dispute), then the balance. (added)
- Plus step-05-overnight-client-job/work/statement-pack/index.md, a table of every customer in the pack, the balance, the stage and the file name. Where a customer gets no reminder, the stage column says why. (added: last sentence)

## Constraints

- Draft only; send nothing and contact nobody.
- Use only the three files named above: figures.csv, customers.csv and the policy. (added: the list)
- Leave out contact names (policy 10.2): address each letter to the customer's accounts team. No bank details. (added: last sentence)
- If something doesn't fit the policy, write it in index.md under "Needs a person" instead of guessing. These always go there (added):
  - an invoice exactly 60 days overdue, because 4.1 says "more than 60" but the 5.1 table says 60
  - whether earlier stages were actually done, which the files don't show
  - that section 5.2's approved templates are not in these files, so the drafts are plain text
- Change no file outside step-05-overnight-client-job/work/statement-pack/.
