# Statement pack index, 2 November 2026

Every Copperleaf customer with at least one invoice past its due date on Monday 2 November 2026 (days overdue taken as given in figures.csv). Every draft is marked DRAFT, NOT SENT. Rosa checks and signs before anything is sent; nothing has been sent and nobody has been contacted.

| Customer | Name | Balance | Stage | File |
| --- | --- | ---: | --- | --- |
| C001 | Harbourline Hotels Group | 10,211.79 | 60 days: hold proposal for the Finance Manager (4.1, 4.3, 5.1) | [C001-harbourline-hotels.md](C001-harbourline-hotels.md) |
| C004 | Brickyard Bistro | 1,880.25 | No reminder: the only overdue invoice is in dispute (policy 6.2) | [C004-brickyard-bistro.md](C004-brickyard-bistro.md) |
| C005 | Morning Tide Coffee | 1,539.89 | No reminder: oldest overdue invoice is 5 days, below the 7-day stage (policy 5.1) | [C005-morning-tide.md](C005-morning-tide.md) |
| C009 | Pocket Espresso Bar | 339.22 | 35 days: phone call by Credit Controller (5.1) | [C009-pocket-espresso.md](C009-pocket-espresso.md) |
| C010 | Riverside Deli | 1,144.43 | 7 days: friendly reminder email (5.1) | [C010-riverside-deli.md](C010-riverside-deli.md) |
| C018 | Station Square Kiosks | 1,277.90 | No reminder: oldest overdue invoice is 3 days, below the 7-day stage (policy 5.1) | [C018-station-square.md](C018-station-square.md) |
| C019 | Westgate College Catering | 7,538.14 | 35 days: phone call by Credit Controller (5.1) | [C019-westgate-college.md](C019-westgate-college.md) |
| C024 | Maple Court Care Home | 2,417.84 | 7 days: friendly reminder email (5.1) | [C024-maple-court.md](C024-maple-court.md) |
| C025 | Fig & Honey Patisserie | 1,316.03 | 7 days: friendly reminder email (5.1) | [C025-fig-and-honey.md](C025-fig-and-honey.md) |
| C030 | Seven Bridges Hostel | 341.14 | 7 days: friendly reminder email (5.1) | [C030-seven-bridges.md](C030-seven-bridges.md) |

Ten customers. Total balance across the pack: 28,006.63.

Summary: 1 hold proposal (C001), 2 call notes for the Credit Controller (C009, C019), 4 friendly reminders (C010, C024, C025, C030), 3 statements with no reminder (C004 disputed only; C005 and C018 under 7 days). No customer reached the 21-day or 45-day stage as its highest stage. No customer's balance is more than 10 percent over its credit limit (policy 4.1); the highest in the pack is C001 at 40.8 percent of its limit. Outside the pack, C015 The Lantern Room has no overdue invoice but is at 92.6 percent of its 7,000 limit (6,484.91).

## Needs a person

1. **An invoice exactly 60 days overdue.** Policy 4.1 says a hold is triggered at *more than* 60 days, but the 5.1 table says 60. No invoice in this pack is at exactly 60 days today, but Harbourline's INV-4161 is at 58 days and reaches 60 on 4 November 2026. Rosa should decide which reading applies.
2. **Whether earlier stages were actually done.** The files don't show whether the 7-day, 21-day, 35-day and 45-day actions were carried out. This matters most for C001 Harbourline (hold proposal drafted with no record of a final notice) and for C009 and C019 (call notes drafted with no record of the 7-day or 21-day reminders). The drafts follow the highest stage reached, as the brief says, but a person should check the history before acting.
3. **No approved templates.** Section 5.2 says reminders are drafted from the approved templates, which are not in these files. All drafts are plain text and need checking against the templates.
4. **Ledger check before sending (5.2).** figures.csv shows open amounts only. Each statement and reminder needs checking against the ledger, so no reminder goes out for an invoice already paid, credited or disputed.
5. **Harbourline's account status.** customers.csv lists C001 as "Active - under review". The files don't say what the review is, or whether it changes the hold decision.
6. **Brickyard Bistro's dispute (C004, INV-4199, 33 days).** The files don't show when the dispute was logged or its reason (policy 6.1). The statement marks it "in dispute" and no reminder is drafted (6.2).

## Run record

- **Finished:** Thursday 10 December 2026, 11:01 UTC (overnight scheduled run in the cloud project).
- **Files read:** step-05-overnight-client-job/work/brief.md; step-02-three-deliverables/work/claude/figures.csv; copperleaf/customers.csv; copperleaf/policies/credit-and-collections-policy.md. No other file was read or used.
- **Files written:** this index and the ten customer files in step-05-overnight-client-job/work/statement-pack/. Nothing outside this folder was changed.
- **Not sure of:**
  - Which invoices to list in a reminder. Each draft lists every overdue invoice that is not disputed, including ones below 7 days (for example C025's INV-4245 at 2 days), so the customer sees one complete picture. Rosa may prefer to list only invoices at or past the stage.
  - Harbourline (C001) is past both the 45-day and the 60-day stages. Following the brief, only the hold proposal (the highest stage) is drafted; no final notice was drafted. If no final notice was ever sent, Rosa may want one too.
  - The statement date is 2 November 2026 as the brief says, though this run happened later. The figures are as at 2 November and were not updated.
  - Short names in file names are my choice (the first two words of the name, without "The"; "fig-and-honey" kept whole).
