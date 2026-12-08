# My checks: Step 02

I did every check myself before keeping the three deliverables.

## My three hand-worked totals

| Total | How I worked it out | My figure |
| --- | --- | --- |
| Grand total still open | Added up `amount_open` in `figures.csv` | 40,048.40 |
| Overdue (excluding the disputed invoice) | Added the 1-30, 31-60, 61-90 and over 90 bands | 19,442.38 |
| Disputed | The one row marked `disputed` (INV-4199) | 1,084.06 |

## The checks

| Check | What I did | What I found |
| --- | --- | --- |
| The grand total, by hand | Added up the open amounts in `figures.csv`. | 40,048.40, the same as Claude reported and the same as the grand total in the sheet (Summary!C8). |
| Three ages, by hand | Worked out days overdue from the due date to 2 November 2026 for three invoices. | INV-4256, due 8 November: not yet due. INV-4224, due 18 October: 15 days, band 1-30. INV-4141, due 22 August: 72 days, band 61-90, the oldest. All three bands are right. |
| The payments really were applied | Looked for two invoices paid by matched payments last week: INV-4215 (PAY-9001) and INV-4258 (PAY-9002). | Neither appears as open in `figures.csv`. |
| The disputed invoice is on its own line | Looked for INV-4199. | It is labelled `disputed`, not in any age band, and not counted in the overdue total. |
| The sheet uses formulas | Clicked the band totals on the Summary sheet. | Each one shows a formula (SUMIFS), not a typed number. |
| All three agree | Compared the total owed and the overdue total in the sheet, the memo and the slides. | Total owed is 40,048.40 and overdue is 19,442.38 in all three. The memo rounds overdue to "about 49%" and the slides show 48.5%, which is the same figure. |
| Every policy claim in the memo is right | Opened the policy at each section the memo cites: 4.1, 4.2, 4.3, 4.4, 5.1, 5.2, 5.3, 6.2, 6.3 and 8.2. | Each section says what the memo says. |
