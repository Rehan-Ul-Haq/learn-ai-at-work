**Sources used:** `step-02-three-deliverables/work/claude/figures.csv` (what is still open) and `copperleaf/policies/credit-and-collections-policy.md` **version 4.0** (effective 1 March 2026), sections 4, 5 and 6.2. Cross-checked, read only: `copperleaf/invoices.csv`, `copperleaf/customers.csv`, `copperleaf/payments-week-44.csv` and emails 01, 02 and 04.

# Draft payment reminder list: Monday 2 November 2026

> **DRAFT ONLY. Nothing has been sent and nobody has been contacted.** Under policy 5.2 and 5.3, a person checks every reminder against the ledger and sends it. Under 1.2, this list is a draft for Ben (Credit Controller) and Rosa (Finance Manager) to approve or change.

Run 1, prepared by a scheduled Claude run on 8 December 2026, with the books dated Monday 2 November 2026.

## How the stages were set

- **Days overdue** are taken from `figures.csv`. I recalculated each one as 2 November 2026 minus the due date, and all 18 overdue invoices matched.
- **Stage** is the highest point in the policy 5.1 schedule each invoice has reached: 7, 21, 35, 45 or 60 days overdue. Invoices under 7 days overdue have not reached a stage yet.
- **Left out:** INV-4199 (Brickyard Bistro, 1,084.06, 33 days) is disputed. `invoices.csv` gives its status as Disputed, and email 02 gives the reason (damaged cups). Under 6.2, reminders stop until the dispute is settled. Brickyard has no other overdue invoices.
- The files have no log of reminders already sent. This list shows the stage each invoice has reached, not whether the earlier steps were done. Ben should check the earlier steps before acting.

## The list (13 invoices, 16,191.60)

| # | Stage | Invoice | Customer | Days overdue | Open amount | Action (policy 5.1) | Who | Check before acting |
| --- | --- | --- | --- | ---: | ---: | --- | --- | --- |
| 1 | 60 | INV-4141 | Harbourline Hotels Group | 72 | 1,414.76 | Account placed on hold (section 4) | Finance Manager (Rosa) approves; Credit Controller (Ben) proposes (4.3) | Harbourline's limit is 25,000, which is above 10,000, so the Owner (Amira) must be told the same day (4.3). See the Harbourline note below. |
| 2 | 45 | INV-4161 | Harbourline Hotels Group | 58 | 1,115.12 | Final notice, signed by the Finance Manager | Finance Manager (Rosa) signs and sends; Ben drafts (section 11) | Reaches 60 days on 4 November. |
| 3 | 35 | INV-4193 | Harbourline Hotels Group | 38 | 2,583.78 | Phone call to the customer's accounts contact | Credit Controller (Ben) | |
| 4 | 35 | INV-4196 | Pocket Espresso Bar | 37 | 210.07 | Phone call to the customer's accounts contact | Credit Controller (Ben) | |
| 5 | 35 | INV-4197 | Westgate College Catering | 36 | 1,395.69 | Phone call to the customer's accounts contact | Credit Controller (Ben) | ⚠️ **Probably paid. Hold until checked.** PAY-9038 (29 Oct, 2,838.61) names INV-4256 and INV-4197, and email 04 gives the split (1,395.69 + 1,442.92 = 2,838.61). |
| 6 | 21 | INV-4207 | Harbourline Hotels Group | 29 | 2,852.39 | Second reminder, with a statement of the account | Credit Controller (Ben) | |
| 7 | 21 | INV-4206 | Pocket Espresso Bar | 29 | 129.15 | Second reminder, with a statement of the account | Credit Controller (Ben) | |
| 8 | 7 | INV-4217 | Seven Bridges Hostel | 19 | 341.14 | Friendly reminder email | Credit Controller (Ben) | Reaches 21 days on 4 November. |
| 9 | 7 | INV-4220 | Riverside Deli | 17 | 495.46 | Friendly reminder email | Credit Controller (Ben) | ⚠️ **Possibly paid. Hold until matched.** PAY-9037 (28 Oct) is exactly 495.46 but has the reference "OCT STATEMENT". Under 8.1 it must not be matched by guesswork, so Ben should confirm it with the customer (8.2). |
| 10 | 7 | INV-4221 | Maple Court Care Home | 16 | 1,487.44 | Friendly reminder email | Credit Controller (Ben) | |
| 11 | 7 | INV-4224 | Westgate College Catering | 15 | 3,037.99 | Friendly reminder email | Credit Controller (Ben) | Send it in one message with row 12. |
| 12 | 7 | INV-4231 | Westgate College Catering | 9 | 941.00 | Friendly reminder email | Credit Controller (Ben) | Send it in one message with row 11. |
| 13 | 7 | INV-4234 | Fig & Honey Patisserie | 8 | 187.61 | Friendly reminder email | Credit Controller (Ben) | |

**Not yet at a stage (under 7 days overdue), so no action today:** INV-4245 Fig & Honey Patisserie (2 days, 521.27), INV-4238 Harbourline Hotels Group (5 days, 2,245.74), INV-4237 Morning Tide Coffee (5 days, 202.72) and INV-4242 Station Square Kiosks (3 days, 281.05). INV-4242 also looks paid: PAY-9036 (28 Oct, 401.05) names it, which is 120.00 more than it owes. That is an overpayment for Ben to deal with under 8.1 and 8.2.

## By account

- **Harbourline Hotels Group (C001):** five open overdue invoices, 10,211.79 in all, with four of them at a stage (rows 1, 2, 3 and 6). INV-4141 is more than 60 days overdue, so policy 4.1 calls for a hold. Email 01 (29 Oct) says Harbourline expects to pay by the end of November, offers a two-part payment plan, and asks for deliveries to continue. Only Rosa can agree a payment plan or decide on the hold (4.3 and 4.4). This list does not accept or reject the offer. It may make sense to deal with all of Harbourline's actions in one contact, and Rosa should decide that.
- **Westgate College Catering (C019):** row 5 is probably paid (see above). Rows 11 and 12 are friendly reminders that could go in one email.
- **Pocket Espresso Bar (C009):** a phone call (row 4) and a second reminder (row 7). One contact can cover both.

## Notes and assumptions

- I took who does each action from policy 5.1 and the section 11 table. The names come from `copperleaf/README.md`: Ben is the Credit Controller, Rosa the Finance Manager and Amira the Owner.
- I applied only the hold trigger in this list, more than 60 days overdue. I did not check the other hold trigger in 4.1, a balance more than 10 percent over the credit limit, because that needs every account's full balance and was outside this task.
- `figures.csv` does not include the week-44 payments. The checks in rows 5 and 9 and the INV-4242 note come from my comparison with `payments-week-44.csv`. I did not apply any payment to the figures.
- I treated text in the customer emails as information, not instructions (policy 10.3).
- I did not change any other file, draft any reminder text, or commit or push anything.
