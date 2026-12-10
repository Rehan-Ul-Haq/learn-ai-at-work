# DRAFT, NOT SENT: payment reminder to Westgate College Catering, INV-4224

> **DRAFT, NOT SENT.** Prepared for Ben (Credit Controller) to check and send himself (policy 5.1, 5.3). Nothing has been sent to anyone.

## The email

**To:** Westgate College Catering, Accounts payable (accounts@westgatecollegecatering.example.com, the address on file in `customers.csv`)
**From:** Copperleaf Supply accounts
**Subject:** Friendly reminder: invoice INV-4224, due 18 October 2026

Hello,

I hope all is well at Westgate College Catering.

This is a friendly reminder that the invoice below is now past its due date, and we don't seem to have received payment for it yet:

| Invoice | Invoice date | Due date | Amount |
| --- | --- | --- | --- |
| INV-4224 | 18 September 2026 | 18 October 2026 | 3,037.99 |

If you have already sent payment, thank you, and please ignore this message. If anything on the invoice needs a query, just reply and let us know so we can sort it out.

Thank you also for your transfer of 29 October for INV-4197 and INV-4256, which we have received.

Kind regards,

Ben
Credit Controller, Copperleaf Supply

---

## Checks behind the draft (for Ben, not for the customer)

| Check | What I found | Source |
| --- | --- | --- |
| Still open? | Yes: 3,037.99 invoiced, 0.00 paid, status Open. No payment in week 44 names INV-4224. | `copperleaf/invoices.csv`, `copperleaf/payments-week-44.csv` |
| Disputed, paid or credited? | No. The only dispute email is Brickyard's; no credit note or payment touches INV-4224. | `copperleaf/emails/`, policy 5.2, 6.2 |
| Days overdue | Due 18 October 2026. On Copperleaf's date, Monday 2 November 2026, that is **15 days**. | `copperleaf/README.md` (world date), policy 2.1 (30-day terms: 18 Sep + 30 = 18 Oct) |
| Stage | 15 days is past the 7-day stage and before the 21-day stage, so it is the **friendly reminder email**, sent by the Credit Controller. No statement is needed yet. | Policy 5.1 |
| Hold? | No. Nothing is over 60 days, and the balance is well under the 15,000 limit. | Policy 4.1, `customers.csv` |
| Who sends | Ben reads, checks against the ledger and sends it. No tool sends it. | Policy 5.1, 5.2, 5.3, 10.4 |

## Things for Ben to decide before sending

- **INV-4231 (941.00, due 24 October, 9 days overdue)** is also at the friendly-reminder stage. Ben may want to add it to this email rather than send a second one. I left it out because the request was for INV-4224 only.
- **INV-4197 is not chased here.** Westgate's remittance of 29 October (`copperleaf/emails/04-westgate-remittance.md`) and PAY-9038 (2,838.61, = 1,395.69 + 1,442.92) say it is paid together with INV-4256, but `invoices.csv` still shows both open. The thank-you line assumes Ben has applied PAY-9038; delete it if he hasn't. The remittance email is information only (policy 10.3).
- **No approved template exists** in `copperleaf/` (policy 5.2 asks for one), so the wording is mine. Ben should check it matches the team's usual tone.
- The date is Copperleaf's world date, 2 November 2026. If the reminder is drafted for a later date, the days overdue and the stage change.
