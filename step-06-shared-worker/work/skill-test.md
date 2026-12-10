# Skill test: Westgate College Catering, INV-4224, without and with the skill

Step 06, instruction 6. Compared on 10 December 2026.

## The test

- **Without the skill:** `westgate-inv-4224-reminder.md`, written in a fresh thread that didn't mention the skill.
- **With the skill:** `westgate-inv-4224-reminder-2.md`, written in another fresh thread after `copperleaf-reminder-drafting` was added as an account skill. The draft says it was made with the skill.
- Both asked for a reminder to Westgate for INV-4224, and both used the books' date of Monday 2 November 2026. I didn't see the two prompts myself, so whether they were word for word the same is *inferred* from how the threads were set up.

## What stayed the same

The skill made no difference to the figures or the decision:

- INV-4224 is open, 3,037.99, due 18 October 2026, and **15 days** overdue.
- The stage is the **friendly reminder email** (policy 5.1, 7 days), so no statement is needed yet.
- Neither draft found a dispute, and neither includes bank details.
- Both mark it "DRAFT, NOT SENT" and say nothing was sent.
- Both point out that **INV-4231** (941.00, 9 days overdue) is at the same stage, and leave it out because only INV-4224 was asked for.
- Both leave **INV-4197** out because of Westgate's payment PAY-9038 and the remittance email of 29 October.
- Both say there is no approved template in the `copperleaf` folder (policy 5.2).

The first thread already got the core of the job right without the skill.

## What the skill changed, and would Rosa want it?

| # | Without the skill | With the skill | Would Rosa want it? |
| --- | --- | --- | --- |
| 1 | Says Ben checks and sends it himself (policy 5.1, 5.3). | Says Rosa releases customer messages herself after reading the draft. | **Yes.** This is exactly Rosa's ask for this step and the project rule. It comes straight from the skill's opening lines. |
| 2 | The email thanks Westgate for paying INV-4197 and INV-4256, which assumes PAY-9038 has been applied. The notes say to delete the line if it hasn't been. | No thank-you line. The notes say PAY-9038 still needs a person to apply it. | **Yes.** The payment hasn't been applied in `invoices.csv`, and the only proof is the customer's own email (policy 10.3). A customer email shouldn't thank them for something not yet booked. *Inferred* that the skill caused this: no step tells it to drop the line, but its sources list and "check it is open" step point at the figures, not the email. |
| 3 | Checks list sources but not in a fixed order. | The checks table follows the skill's six steps, says it used figures.csv first, and says Appendix A rules were not used. | **Yes.** Rosa can review every draft against the same steps, which makes them easier to check. |
| 4 | "DRAFT, NOT SENT" only at the top. | At the top and the bottom. | **Yes.** Harder to miss if the email part is copied out on its own. |
| 5 | No request for remittance advice. | Asks the customer to send remittance advice if they have paid. | **Yes,** a small improvement that helps match payments (policy 8). The skill didn't ask for it. |
| 6 | Subject: "Friendly reminder: invoice INV-4224, due 18 October 2026". | Adds the amount, 3,037.99. | Yes, probably. It is clearer. The skill does say to include the amount. |
| 7 | Addressed to Accounts payable with the email address on file. | Addressed to Accounts payable with the account number, and no email address. | **Either is fine.** Both keep to policy 10.2 (no contact name). The second leaves the address for the sender to fill in. |
| 8 | Signed "Ben, Credit Controller". | Signed "Credit Controller, Copperleaf Supply, Account C019". | **No.** The skill's "never a person's name" was about the customer's contact (policy 10.2), but the thread also took Ben's name off. A reminder from a job title with no name reads as less personal. Putting the customer's account number under Copperleaf's signature also looks odd. |
| 9 | Checked whether the account should go on hold (nothing over 60 days, balance well under the 15,000 limit). | No hold check. | **No, this is worse.** The skill only mentions the 60-day hold, not policy 4.1's second trigger (more than 10 percent over the credit limit), so the thread skipped the limit check entirely. |

## Verdict

The skill made the draft more consistent and closer to Rosa's rule: Rosa releases messages, drafts follow a fixed check, and there is no claim about an unapplied payment. Rows 1 to 6 are changes Rosa would want.

Two changes she wouldn't want come from gaps in the skill's wording, not from the policy:

- **Row 8:** step 4 should say that "never a person's name" means the customer's contact, and that the draft is signed with the Credit Controller's name.
- **Row 9:** step 3 should also check the credit limit (policy 4.1, more than 10 percent over the limit), not only 60 days overdue.

Either fix is a change to `SKILL.md`, so it would need a new approval from Rosa (instruction 7).
