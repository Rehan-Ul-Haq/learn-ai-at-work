# Rounds

## Round 1

Reviewer: Claude, a separate reviewer thread that did not write the draft and has not seen any grade from the writer. Graded against `goal.md`. Each figure was rechecked by adding up `step-02-three-deliverables/work/claude/figures.csv`, and each policy claim was checked against `copperleaf/policies/credit-and-collections-policy.md` (v4.0).

**Basis.** `figures.csv` leaves out the payments that still need a person to check them, as the goal says. The 40,048.40 total is right on that basis. The bootcamp answer key's 36,878.25 uses a different basis, so the draft is not marked down for differing from it.

### Figure check

| Figure in the summary | From figures.csv | Result |
| --- | --- | --- |
| Total owed 40,048.40, 43 invoices | 40,048.40, 43 rows | ✓ |
| Not yet due 19,521.96 (48.7%) | 19,521.96 (48.75%) | ✓ |
| 1–30 days 12,722.96 (31.8%) | 12,722.96 (31.77%) | ✓ |
| 31–60 days 5,304.66 (13.2%) | 5,304.66 (13.25%) | ✓ |
| 61–90 days 1,414.76 (3.5%) | 1,414.76 (3.53%) | ✓ |
| More than 90 days 0.00 | no rows | ✓ |
| Total overdue 19,442.38 (48.5%) | 12,722.96 + 5,304.66 + 1,414.76 = 19,442.38 (48.55%) | ✓ |
| In dispute 1,084.06 (2.7%) | INV-4199, 1,084.06 (2.71%) | ✓ |
| Bands add up | 19,521.96 + 19,442.38 + 1,084.06 = 40,048.40 | ✓ (the rounded shares add to 99.9%, which is normal) |
| Harbourline owes 10,211.79 (25.5%) | 5 invoices, 10,211.79 (25.50%), the largest. Westgate is next at 7,538.14 | ✓ |
| Oldest Harbourline invoice 1,414.76, 72 days | INV-4141, 72 days, the only 61–90 row | ✓ |

All the policy claims check out: 2.1 (30 days), 4.1, 4.2, 4.3, 5.1 (7, 21, 35 and 45 days, and the Finance Manager signs the final notice), 6.2, the version (4.0) and the effective date (1 March 2026). The definition of "overdue" matches Appendix B. No figure or claim is wrong.

### Grades

| # | Criterion | Grade |
| --- | --- | --- |
| 1 | Total and overdue, by age band | 3 |
| 2 | Largest single exposure | 3 |
| 3 | What the policy does about late accounts | 3 |
| 4 | True to the sources | 2 |
| 5 | Clear to a bank, on one page | 2 |

**1. Total and overdue: 3.** Every band matches and adds up, and the dispute has its own line: "In dispute (shown separately) | 1,084.06 | 2.7%". It earns the 3 with the shares and the one-line note: "The amount in dispute is one invoice that a customer has questioned."

**2. Largest exposure: 3.** "Harbourline Hotels Group owes 10,211.79, or 25.5% of the total. Its oldest unpaid invoice, 1,414.76, is 72 days overdue." The customer is right and the amount is right, and the line also gives the share and the age of the oldest invoice.

**3. Policy: 3.** Sections 5.1, 4.1 and 6.2 are each stated correctly and cited. It earns the 3 with 4.3 and with "Applied today, Harbourline's 72-day invoice meets the hold rule." One small gap: 4.3 also says the Owner is told the same day when a customer's limit is above 10,000. That can't be judged from the two allowed sources (see the note at the end), so it doesn't cost a grade.

**4. True to the sources: 2, not 3.** Everything traces, the basis sentence is there ("Payments that still have to be checked by a member of the finance team have not been deducted yet.") and the Sources line names both files. It misses a 3 because one sum can't be redone from the page: Harbourline's "10,211.79" is the total of five invoices, and the page doesn't show them. The same goes for "43 unpaid invoices".

**5. Clear to a bank: 2, not 3.** It fits one page, it opens with a two-line bottom line, it names roles rather than people, and no file names appear above the Sources line. Two things would still need explaining to a bank:
- The definition says "'Overdue' means past its due date and not fully paid", but the disputed invoice is past its due date (33 days) and is left out of "Total overdue". A lender who reads that definition and then adds up the table will find a gap of 1,084.06.
- "Harbourline's 72-day invoice meets the hold rule" leaves the bank's obvious question open: is the account on hold now? The sources don't say, and the page doesn't say that they don't.

### The three changes that would most improve it

1. **Make "overdue" consistent with the dispute.** Either write "Total overdue (not counting the disputed invoice)", or add a line: "Including the disputed invoice, 20,526.44 (51.3%) is past its due date." (19,442.38 + 1,084.06 = 20,526.44, which is 51.25% of 40,048.40.)
2. **Show where Harbourline's 10,211.79 comes from, and what that means.** By age band, Harbourline owes 1,414.76 at 61–90 days, 3,698.90 at 31–60 days (1,115.12 + 2,583.78) and 5,098.13 at 1–30 days (2,852.39 + 2,245.74), with nothing not yet due. So **all of its balance is overdue, and it makes up 52.5% of everything overdue** (10,211.79 ÷ 19,442.38). This is the most important risk fact for the bank, and the page doesn't say it yet. It also makes the 10,211.79 easy to redo, which lifts criterion 4 to a 3.
3. **Say what the hold means today.** Add one line, for example: "The sources don't record whether the hold has been placed yet." You could also note that Harbourline's 58-day invoice (1,115.12) passes 60 days on 4 November. Keep it to facts the sources support.

### Note for Rehan (about the goal, not the draft)

`goal.md` allows only `figures.csv` and the policy as sources. But the second hold trigger (more than 10 percent over the credit limit, 4.1) and the Owner rule in 4.3 depend on credit limits, which are only in `copperleaf/customers.csv` (policy 3.2). The README's Check it step also asks you to compare the largest exposure with its limit in `customers.csv`. So the summary can't fully apply 4.1 without a third source. For reference, Harbourline's limit in `customers.csv` is 25,000, so it is well within that limit and the 72-day invoice is the only thing that triggers the hold. Decide whether to add `customers.csv` to the goal before Round 2.

## Round 2

Same reviewer, same `goal.md` (it hasn't changed since Round 1, so `customers.csv` is still not an allowed source). I graded the revised `bank-summary.md`.

### Figure check (new figures only; everything from Round 1 is unchanged and still matches)

| New figure in the summary | Check | Result |
| --- | --- | --- |
| Overdue including the dispute 20,526.44 (51.3%) | 19,442.38 + 1,084.06 = 20,526.44, which is 51.25% of 40,048.40 | ✓ |
| Harbourline 31–60 days 3,698.90 | INV-4161 1,115.12 + INV-4193 2,583.78 | ✓ |
| Harbourline 1–30 days 5,098.13 | INV-4207 2,852.39 + INV-4238 2,245.74 | ✓ |
| Harbourline total | 1,414.76 + 3,698.90 + 5,098.13 = 10,211.79, with no Harbourline invoice not yet due | ✓ |
| 52.5% of everything overdue | 10,211.79 ÷ 19,442.38 = 52.52% | ✓ |
| 1,115.12 is 58 days overdue and reaches 60 days on 4 November | INV-4161 was due 5 Sep, so it is 58 days overdue on 2 Nov and 60 days on 4 Nov | ✓ |

No figure or claim is wrong.

### Grades

| # | Criterion | Round 1 | Round 2 |
| --- | --- | --- | --- |
| 1 | Total and overdue, by age band | 3 | 3 |
| 2 | Largest single exposure | 3 | 3 |
| 3 | What the policy does about late accounts | 3 | 3 |
| 4 | True to the sources | 2 | 3 |
| 5 | Clear to a bank, on one page | 2 | 3 |

**1 to 3: unchanged at 3.** Nothing in these parts was lost. The new line in criterion 3, "The sources don't record whether the hold has been placed yet.", is honest and traceable.

**4. True to the sources: 3.** The one sum that couldn't be redone now can: "across five invoices: 1,414.76 at 61–90 days, 3,698.90 at 31–60 days (1,115.12 + 2,583.78) and 5,098.13 at 1–30 days (2,852.39 + 2,245.74)". Every share and sum on the page can now be redone from the page. The count "43 unpaid invoices" still can't, but it is a count, not a share or a sum, so it doesn't cost the 3.

**5. Clear to a bank: 3.** Both Round 1 gaps are closed. The table now says "Total overdue (not counting the disputed invoice)" and adds "Including the disputed invoice, 20,526.44 (51.3%) is past its due date", so the definition and the table agree. The hold status is no longer left as an open question. It still reads as one page with a two-line bottom line.

**Stop here.** Every criterion is 3. More rounds would only polish the writing, which is the README's reason for stopping.

### Three small changes, none needed for the grade

1. **"Reaches 60 days on 4 November."** Policy 4.1 triggers a hold at *more than* 60 days, which for this invoice is 5 November, while the 5.1 table lists the hold "at 60". A bank could ask which date counts. Either say "passes 60 days on 5 November (section 4.1)", or drop the line. (The policy itself is a little inconsistent here: 4.1 says more than 60, the 5.1 table says 60.)
2. **Put the concentration in the bottom line.** The most important risk fact is now in the body: one customer is 52.5% of everything overdue. The two-line bottom line doesn't mention it, and a bank reading only the top would miss it.
3. **Watch who wrote what.** Round 2 copies several of the reviewer's suggested sentences word for word. That's fine for accuracy, but Rosa signs this, so read those lines as your own before the human check.
