# DRAFT, NOT SENT

**Payment reminder: Westgate College Catering (C019), INV-4224**

Made with the `copperleaf-reminder-drafting` skill (account skill). Stage: friendly reminder email (policy 5.1, 7 days). Prepared for the Credit Controller. Nothing has been sent: Rosa, the Finance Manager, releases customer messages herself after reading the draft (policy 5.3).

---

**To:** Accounts payable, Westgate College Catering (account C019)
**From:** Credit Controller, Copperleaf Supply
**Subject:** Friendly reminder: invoice INV-4224, 3,037.99, due 18 October 2026

Hello,

We hope all is well at Westgate College Catering.

This is a friendly reminder that the invoice below is now past its due date, and our records don't yet show a payment for it:

| Invoice | Invoice date | Due date | Amount |
| --- | --- | --- | --- |
| INV-4224 | 18 September 2026 | 18 October 2026 | 3,037.99 |

If you've already sent this payment, thank you, and please ignore this note. It would help us if you could send the remittance advice so we can match it.

If anything about the invoice needs checking, just reply and we'll be glad to look into it.

Kind regards,

Credit Controller
Copperleaf Supply
Account C019

---

# DRAFT, NOT SENT

## What I checked (for the person who reviews this draft)

| Skill step | What I checked | Result |
| --- | --- | --- |
| 1. Open, not disputed | `step-02-three-deliverables/work/claude/figures.csv`, cross-checked with `copperleaf/invoices.csv` and `payments-week-44.csv`. Searched all four emails in `copperleaf/emails/`. | INV-4224 is open, 3,037.99, nothing paid. No payment in week 44 names it. No email raises a dispute about it. |
| 2. Days overdue | Books' date Monday 2 November 2026 (`copperleaf/README.md`) minus due date 18 October 2026. | 15 days. Matches figures.csv (15, band 1-30). |
| 3. Stage (5.1) | 15 days is past 7 and short of 21. | Friendly reminder email, by the Credit Controller. No statement of account needed yet. |
| 4. Draft | Addressed to the contact role from `customers.csv` ("Accounts payable"), not a person's name (10.2). No bank details. | Copperleaf has no approved templates in the `copperleaf` folder (5.2 says reminders are drafted from them), so this is written from scratch. Rosa may want a template before release. |
| 5. Marked | "DRAFT, NOT SENT" at top and bottom. | Done. |
| 6. Saved | Only in `step-06-shared-worker/work/`. | Done. `westgate-inv-4224-reminder.md` was not changed. |

Notes for Rosa and Ben:

- **INV-4231** (941.00, due 24 October, 9 days overdue) is at the same friendly-reminder stage. You may want to add it to this email. I left it out because the request was for INV-4224 only.
- **INV-4197** (1,395.69, 36 days) is left out. PAY-9038 (2,838.61, 29 October) and Westgate's remittance email of 29 October say it was paid with INV-4256. That payment still needs a person to apply it, so check it before any phone call on INV-4197.
- Policy version 4.0 used. The archive sheet and the old 45-day terms (Appendix A) were not used.
