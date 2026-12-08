# My checks: Step 01

## 5b. Five payments that don't add up

I checked each payment in `payments-week-44.csv` against its invoice in `invoices.csv` myself.

| Payment | What is wrong | How I know |
| --- | --- | --- |
| PAY-9035 (Bluebell Tea House, 50.49) | Part payment. Only about half the invoice is paid, so 50.50 is still open. | INV-4247 is 100.99 and nothing was paid on it before. 100.99 − 50.49 = 50.50. |
| PAY-9036 (Station Square Kiosks, 401.05) | Overpayment of 120.00. | INV-4242 is only 281.05. 401.05 − 281.05 = 120.00. |
| PAY-9039 (Sunny Side Diner, 792.45) | Paid twice. | PAY-9001 on 27 October already paid INV-4215 for the same 792.45. This second payment on 30 October has the same payer, reference and amount. |
| PAY-9040 (Quarry Lane Café, 152.91) | Pays an invoice that is already paid. | INV-4122 shows 152.91 paid and status Paid. None of Quarry Lane's open invoices is 152.91. |
| PAY-9042 (Little Fern Café, 212.40) | Can't be matched. The invoice number doesn't exist. | There is no INV-9999 in `invoices.csv`, and none of Little Fern's open invoices is 212.40. |

## 9. My checks on Claude's work

I did each of these myself in my spreadsheet, using `payments-week-44.csv`, `invoices.csv` and Claude's `payment-matches.csv`.

| Check | What I did | What I found |
| --- | --- | --- |
| Every payment is there, once | Opened both files and compared the rows. | Both have 42 payments, and every payment ID appears once. |
| The total is right | Added up the amount column of `payments-week-44.csv`. | 31,367.91, the same as in the summary for Rosa. |
| Spot-check five matches | Looked up PAY-9001, PAY-9002, PAY-9003, PAY-9004 and PAY-9006 in `invoices.csv`. | Each one has the right customer, the right invoice number and exactly the open amount. |
| Every "needs a person" has a reason I agree with | Looked at each of the 8 payments and their invoices. | I agree with all 8: a part payment, an overpayment, no reference, one payment for two invoices, a duplicate, an invoice already paid, a payer who isn't a customer, and an invoice that doesn't exist. |
| Nothing was guessed | Checked that only the 34 exact matches have an amount applied. | All 8 that need a person show 0.00 applied. |
| Nothing changed that shouldn't | Looked at the Changes tab in GitHub Desktop. | Only files in this step's folder have changed. |

The counts were right: 34 matched (25,784.54) and 8 need a person (5,583.37). The only figure that differed from the step's answer was the money left unallocated. Claude first held all 8 payments, 5,583.37. The step's answer is 2,413.22 because it assumes the part payment, the invoice part of the overpayment and the split payment are applied once Rosa approves. Both are right under their own assumption. I had the summary changed to lead with 2,413.22 and say that assumption.
