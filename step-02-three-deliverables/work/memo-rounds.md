# Memo rounds: overdue memo to Amira

## Round 1

**Reviewed as:** Amira, Owner and Managing Director
**Grade:** 6.5 / 10

**What works:** the figures are right and add up to the ledger. The disputed invoice is kept apart from ordinary overdue debt. Every action cites a policy section, and nothing is recommended that the policy doesn't support.

**What holds it back:** it reads like a working note for Ben and Rosa, not a memo for the owner. Amira has to read the whole table to find out what she needs to know and what, if anything, she needs to do.

**The three changes that would raise the grade most, in order:**

1. **Open with the bottom line and Amira's part in it.** Two or three lines before any figures: Harbourline is the one serious problem, its account goes on hold once Rosa approves, and Amira will be told that day as the policy requires. Then say plainly that nothing else in the memo needs her decision. Today the "DECISION" items are mixed together, and the Brickyard credit note is marked as a possible decision for Amira even though it can't be above 1,084.06, so it is Rosa's or Ben's to approve.
2. **Make Harbourline the story, in business terms.** It owes 10,211.79, about a quarter of everything owed, and a hold stops deliveries to a large customer. The memo should say that, and say what Harbourline has offered: its email of 29 October proposes paying by the end of November or a two-part payment plan, and a written plan is one way the hold can be lifted (4.4). Without this, Amira sees a hold but not the choice behind it.
3. **Cut the reminder detail and make the figures easier to read.** Amira doesn't need every reminder step for every invoice. Put that in an attachment or leave it to Rosa, and keep one line per account. Give overdue as a share of the total (19,442.38 of 40,048.40, about 49%). Move the note about the 5,583.37 of unapplied payments out of the date line into one clear sentence, saying it makes Westgate's balance look higher than it really is.

**Still to confirm:** that the memo fits on one page, which hasn't been checked in Word.

## Round 2

**Reviewed as:** Amira, Owner and Managing Director
**Grade:** 8 / 10

**What improved:** I now know in the first paragraph what the problem is and what my part is. Harbourline reads as a business decision, not a list of reminders. The table is short enough to take in at a glance. The figures are unchanged and still match `figures.csv`.

**What still holds it back, in order:**

1. **No one signs it.** "Finance team (draft prepared with Claude)" doesn't tell me who stands behind the figures. A memo to the owner should come from a named person, such as Rosa or whoever checked it, so I know who to ask.
2. **The Harbourline choice is half-explained.** The memo says Harbourline offers to pay by the end of November, but not what that means: its oldest invoice would then be about 100 days overdue. That timing is what Rosa is really weighing when she decides on a payment plan, and I'd want to see it.
3. **One page is still unconfirmed.** Nobody has opened it in Word to check.

**A caution on this grade:** the same AI wrote the memo and graded it in both rounds. The Dr. Gilsdorf method asks for an independent review from a different AI before the grade is trusted.

## Round 3

**Reviewed as:** Amira, Owner and Managing Director
**Grade:** 8.5 / 10

**What improved:** the memo now comes from a named person, so I know who to ask. The Harbourline paragraph shows the real trade-off: waiting for payment at the end of November means its oldest invoice reaches 100 days overdue.

**What still holds it back, in order:**

1. **"Figures checked by me" must be true before it goes.** The sender line now says Rehan checked the figures against the ledger. That is only true once Rehan has done it; otherwise it presents unchecked work as checked.
2. **One sentence overstates the hold.** "Its three hotels would stop receiving our goods" goes further than the policy. A hold stops delivery *on credit* (4.2); Harbourline could still pay up front. It should say "would stop receiving goods on credit".
3. **One page is still unconfirmed.** Nobody has opened it in Word to check.

**A caution on this grade:** the same AI wrote the memo and graded it in all three rounds. A review from a different AI is still needed before the grade is trusted.

## Round 4

**Reviewed as:** Amira, Owner and Managing Director
**Grade:** 8.5 / 10

**What improved:** the hold is now described accurately. Harbourline's hotels would stop receiving goods on credit and would have to pay up front (4.2), not lose supply altogether.

**Why the grade didn't move:** that sentence was a small overstatement, so fixing it removes a risk rather than adding value. The two things that held the memo back in Round 3 are still open, and either could matter more than anything else on the page.

**What still holds it back, in order:**

1. **"Figures checked by me" must be true before it goes.** The sender line says Rehan checked the figures against the ledger. Until Rehan has done that, the memo presents unchecked work as checked.
2. **One page is still unconfirmed.** Nobody has opened it in Word to check.

**A caution on this grade:** the same AI wrote the memo and graded it in all four rounds. A review from a different AI is still needed before the grade is trusted.

## Round 5: independent review by ChatGPT

**Reviewer:** ChatGPT, given the Round 4 memo and `figures.csv` only. It did not see the credit policy, the customer emails or the payment records, and says so.
**Grade:** 8.5 / 10. "Very good, needs minor improvements before sending."

| Area | Score |
| --- | --- |
| Numerical accuracy | 10 / 10 |
| Clarity and readability | 9 / 10 |
| Executive relevance | 8.5 / 10 |
| Actionability | 7.5 / 10 |
| Risk assessment | 7.5 / 10 |

**Its verification:** it recalculated the totals, age bands and customer balances from all 43 rows of `figures.csv` and found no discrepancies. It could not verify the figures that don't come from that file: the 34 matched and 8 unapplied payments, the 5,583.37 unapplied, Westgate's 2,838.61 (which it notes matches INV-4256 plus INV-4197 exactly), Harbourline's three hotels, and the credit-limit claim. It calls these verification limits, not errors.

**Its main criticism:** the memo explains the situation better than it recommends what should happen next.

**Its improvement list, in its order:**

| Priority | Improvement |
| --- | --- |
| Critical | Add a specific recommendation for Harbourline |
| High | Add deadlines to every action |
| High | Quantify customer concentration risk (Harbourline and Westgate together: 17,749.93, 44.3%) |
| High | Show Westgate's possible balance after the payment is applied (4,699.53) |
| Medium | Say that including the disputed invoice, 51.25% is past due |
| Medium | Clarify the consequences of a credit hold |
| Medium | Name the currency |
| Low | Add a date for the next update to Amira |

It also suggested a new opening with a recommendation (Rosa approves the hold and seeks a written payment plan with firm dates) and a seven-day update, noting that these are its proposals, not company requirements. It added that calling Harbourline "the one serious problem" may understate the wider exposure.

### My check of this review

**Its figures:** I re-did its new figures from `figures.csv` and they are right: 17,749.93 (44.3%), 4,699.53, 51.25%, and The Lantern Room 6,484.91 (16.2%).

**Two of its "can't verify" points can be verified from the client files:** the credit-limit claim is true (I checked every balance against `customers.csv`), and the 8 unapplied payments total 5,583.37 in Step 01's `payment-matches.csv`. It also lists "keeps the report to one page" as a strength, but it is not clear it saw the page layout, so that still needs checking in Word.

**Which suggestions the policy supports:**

| Suggestion | Supported? |
| --- | --- |
| Recommend the Harbourline hold | Yes. The hold is required, not optional, once an invoice is over 60 days (4.1). |
| Recommend seeking a payment plan | Partly. The policy allows a written plan as a way to lift the hold (4.4), but doesn't say to seek one. It stays Rosa's decision, so the memo can offer it as an option, not a recommendation. |
| Deadlines on every action | Only where the policy gives them: Amira told the same day (4.3), unapplied payments followed up within 5 working days (8.2), reminders at 7, 21, 35, 45 and 60 days (5.1). Other deadlines would be invented. |
| Concentration risk, Westgate's adjusted balance, 51.25% with the disputed invoice | Fine to add. They are facts from the figures, not recommendations. |
| Clarify the hold | Already done in Round 4 (4.2). |
| Name the currency | No. None of the client files name a currency, so adding one would be a guess. |
| A seven-day update to Amira | Not in the policy. Only add it if Rosa or Rehan decides to. |

## Round 6

**Changes made (only the ChatGPT suggestions the policy supports):**

1. **Concentration:** Harbourline and Westgate together owe 17,749.93, 44.3% of the total.
2. **Westgate's adjusted balance:** 7,538.14 would fall to 4,699.53 once its unapplied 2,838.61 is applied.
3. **Disputed debt:** overdue is about 49%, or about 51% if the disputed invoice is included.
4. **Payment plan:** now an option for Rosa, not a recommendation. The memo says the policy allows a written plan as a way to lift the hold but doesn't require one (4.4).
5. **Deadlines, only where the policy sets them:** Amira told the same day (4.3, already there), Ben contacts customers about unapplied payments within 5 working days (8.2), and reminders at 7, 21, 35 and 45 days (5.1).

Not made: a currency (no client file names one), a seven-day update to Amira, and any other deadline (not in the policy).

All figures re-checked: every figure in the memo matches `figures.csv`, apart from 5,583.37 and 2,838.61, which come from Step 01's `payment-matches.csv`. 17,749.93 / 40,048.40 = 44.3%; 20,526.44 / 40,048.40 = 51.25%; 7,538.14 − 2,838.61 = 4,699.53.

**Reviewed as:** Amira, Owner and Managing Director
**Grade:** 9 / 10

**What improved:** I can now see how much rides on two customers, what Westgate really owes, and when each next step is due under the policy. The payment plan is clearly Rosa's choice. Rehan has confirmed the Round 5 version fits on one page.

**What still holds it back, in order:**

1. **"Figures checked by me" must be true before it goes.** ChatGPT's recalculation is a second opinion, not Rehan's own check.
2. **One page needs a second look.** This round adds about four lines, so it should be checked in Word again.
3. **It still recommends little.** That is by design: the brief says to recommend nothing the policy doesn't support, so the memo leaves choices to Rosa. An owner might still want the finance team's view, which Rosa would have to give.
