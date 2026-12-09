# Fact check: bank summary

Every figure and policy claim in `work/bank-summary.md`, traced to its source. I tick the last column only after confirming it myself.

## Figures

| # | Figure in the summary | Source | How to confirm | ✓ |
| --- | --- | --- | --- | --- |
| 1 | 43 unpaid invoices | `figures.csv` | Count the rows (not counting the header) | ✓ |
| 2 | Total owed 40,048.40 | `figures.csv`, `amount_open` | Add up the whole column in a spreadsheet | ✓ |
| 3 | Not yet due 19,521.96 | `figures.csv`, rows with `age_band` = not yet due | Filter and add up | ✓ |
| 4 | 1–30 days 12,722.96 | `figures.csv`, `age_band` = 1-30 | Filter and add up | ✓ |
| 5 | 31–60 days 5,304.66 | `figures.csv`, `age_band` = 31-60 | Filter and add up | ✓ |
| 6 | 61–90 days 1,414.76 | `figures.csv`, `age_band` = 61-90 (one row, INV-4141) | Filter and add up | ✓ |
| 7 | More than 90 days 0.00 | `figures.csv` | No row has `age_band` = over 90 | ✓ |
| 8 | Total overdue 19,442.38 (not counting the dispute) | Sum of rows 4 to 7 | 12,722.96 + 5,304.66 + 1,414.76 + 0.00 = 19,442.38 | ✓ |
| 9 | In dispute 1,084.06 | `figures.csv`, INV-4199, `age_band` = disputed | One row | ✓ |
| 10 | Bands add up to the total | Rows 3, 8 and 9 | 19,521.96 + 19,442.38 + 1,084.06 = 40,048.40 | ✓ |
| 11 | Past due including the dispute 20,526.44 | Rows 8 and 9 | 19,442.38 + 1,084.06 = 20,526.44 | ✓ |
| 12 | Shares: 48.7%, 31.8%, 13.2%, 3.5%, 0.0%, 2.7%, overdue 48.5% | Each amount ÷ 40,048.40 | 48.75%, 31.77%, 13.25%, 3.53%, 0.00%, 2.71%, 48.55%; rounded rows add up to 99.9% | ✓ |
| 13 | Past due including the dispute 51.3% | 20,526.44 ÷ 40,048.40 | 51.25% | ✓ |
| 14 | Almost all overdue is under 60 days | Rows 4, 5 and 8 | (12,722.96 + 5,304.66) ÷ 19,442.38 = 92.7% | ✓ |
| 15 | Harbourline owes 10,211.79, the largest balance | `figures.csv`, the five C001 rows | 1,414.76 + 1,115.12 + 2,583.78 + 2,852.39 + 2,245.74 = 10,211.79. Next largest is Westgate, 7,538.14 | ✓ |
| 16 | Harbourline 25.5% of the total | 10,211.79 ÷ 40,048.40 | 25.50% | ✓ |
| 17 | Harbourline 1–30 days 5,098.13 | INV-4207 2,852.39 + INV-4238 2,245.74 | Add them | ✓ |
| 18 | Harbourline 31–60 days 3,698.90 | INV-4161 1,115.12 + INV-4193 2,583.78 | Add them | ✓ |
| 19 | All of Harbourline's balance is overdue | `figures.csv`, C001 rows | None of the five is "not yet due" | ✓ |
| 20 | Harbourline 52.5% of overdue (not counting the dispute) | 10,211.79 ÷ 19,442.38 | 52.52% | ✓ |
| 21 | Harbourline 49.7% of overdue (including the dispute) | 10,211.79 ÷ 20,526.44 | 49.75% | ✓ |
| 22 | Oldest Harbourline invoice 1,414.76, 72 days | `figures.csv`, INV-4141, due 22 August 2026 | 2 November minus 22 August = 72 days | ✓ |
| 23 | Next-oldest 1,115.12, 58 days, reaches 60 days on 4 November | `figures.csv`, INV-4161, due 5 September 2026 | 5 September + 60 days = 4 November | ✓ |

## Policy claims

All from `copperleaf/policies/credit-and-collections-policy.md`.

| # | Claim in the summary | Section | What the policy says | ✓ |
| --- | --- | --- | --- | --- |
| 24 | Version 4.0, effective 1 March 2026 | Header table | Version 4.0; effective from 1 March 2026 | ✓ |
| 25 | Standard terms are 30 days from the invoice date | 2.1 | "Our standard payment terms are 30 days from the invoice date." | ✓ |
| 26 | "Overdue" means past its due date and not fully paid | Appendix B | "Overdue: past the due date and not fully paid." | ✓ |
| 27 | Reminders at 7 (email), 21 (with a statement), 35 (phone call), 45 (final notice signed by the Finance Manager) and hold at 60 days | 5.1 | The table lists exactly these five stages | ✓ |
| 28 | Hold when any invoice is more than 60 days overdue, or the balance is more than 10% over the credit limit | 4.1 | Both triggers, as stated. (5.1's table says 60; 4.1 says more than 60.) | ✓ |
| 29 | No new orders delivered on credit while on hold | 4.2 | "While an account is on hold, no new orders are delivered on credit." | ✓ |
| 30 | Credit Controller proposes a hold, Finance Manager approves | 4.3 | First two sentences of 4.3 | ✓ |
| 31 | Reminders stop on a disputed invoice; other invoices still chased | 6.2 | Both sentences of 6.2 | ✓ |
| 32 | Harbourline's 72-day invoice meets the hold rule | 4.1 with row 22 | 72 is more than 60 | ✓ |

## Statements that aren't figures or policy

| # | Statement | Where it comes from | ✓ |
| --- | --- | --- | --- |
| 33 | Only exactly matched payments are deducted; payments still to be checked are not | How `figures.csv` was built in Step 02 (only rows marked "matched" in Step 01's `payment-matches.csv` were applied), and the basis set in `goal.md` | ✓ |
| 34 | The sources don't record whether the hold has been placed | Neither `figures.csv` nor the policy has a column or record for holds | ✓ |

## Totals added up

Added up straight from all 43 rows of `figures.csv` on 9 December 2026:

- **Total owed:** sum of `amount_open` = **40,048.40** (matches the summary)
- **Overdue total:** sum of `amount_open` where `age_band` is 1-30, 31-60, 61-90 or over 90 = **19,442.38** (matches the summary)

## Largest exposure against its credit limit

Harbourline Hotels Group (C001) owes 10,211.79. Its credit limit in `copperleaf/customers.csv` is 25,000, so its balance is 40.8% of its limit and well within it. The 10%-over-limit trigger in 4.1 doesn't apply. Only the 72-day invoice triggers the hold.

Because the limit is above 10,000, section 4.3 also says the Owner is told the same day a hold is placed. The summary leaves this out, as I decided when I rejected ChatGPT's point 5.

## Anything I couldn't trace

None.

Checked by Rehan, 9 December 2026
