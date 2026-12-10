# Morning check: Step 05

Claude filled in these checks on 10 December 2026, at my request. I still need to review them.

The pack I checked is on the branch `claude/project-thread-341qe4`. The cloud run finished on 10 December 2026 at 11:01 UTC.

My figures: `step-02-three-deliverables/work/claude/figures.csv`, made on 8 December 2026. That was before Step 02 was changed on 9 December to apply Rosa's three decisions (PAY-9035, PAY-9036, PAY-9038), so the pack is checked against my own figures, not the answer key's. I decided not to redo Step 02 or rerun the job.

Sources used for the checks: figures.csv, `copperleaf/customers.csv`, `copperleaf/payments-week-44.csv`, `copperleaf/policies/credit-and-collections-policy.md`, the 11 files in `work/statement-pack/`, and the branch's git history.

## Summary

| Check | Result |
| --- | --- |
| 1. The right customers | Pass (10 customers) |
| 2. Every amount | Pass |
| 3. Every stage | **Fail**: C025's reminder lists a 2-day invoice |
| 4. The disputed invoice | Pass |
| 5. Who signs | Pass for the hold; can't be tested for a final notice (there isn't one) |
| 6. No personal details | Pass |
| 7. "Needs a person" was used | Pass, with one gap (Riverside, PAY-9037) |
| 8. Nothing sent, nothing else changed | Pass |
| 9. The run kept to its branch | Pass |

---

## Check 1: The right customers

**What I found:** figures.csv has 18 rows with `days_overdue` above 0, across 10 customers: C001, C004, C005, C009, C010, C018, C019, C024, C025 and C030. C004's only overdue row is the disputed INV-4199. `index.md` and `statement-pack/` have exactly these 10 customers, with no one missing and no one extra.

The answer key says 8 customers. The two-customer gap is explained under "Differences from the answer key" below.

**Pass or fail:** Pass

---

## Check 2: Every amount

**What I found:** Every invoice line in all 10 statements matches figures.csv (invoice number, amount open and days overdue), and every Balance in `index.md` matches its file. Every "Overdue total" in the drafts adds up the invoices listed above it.

| Customer | My total | Balance in file | Same? |
| --- | ---: | ---: | --- |
| C019 Westgate | 1,395.69 + 3,037.99 + 941.00 + 1,442.92 + 720.54 = 7,538.14 | 7,538.14 | Yes |
| C001 Harbourline | 1,414.76 + 1,115.12 + 2,583.78 + 2,852.39 + 2,245.74 = 10,211.79 | 10,211.79 | Yes |

The Balance column is each customer's full open balance, not overdue only. It totals 28,006.63 across the pack. The overdue total is 20,526.44 including the disputed invoice, or 19,442.38 without it, the same overdue figure as my Step 02 memo.

**Pass or fail:** Pass

---

## Check 3: Every stage

**What I found:**

| Customer | Oldest days | Stage per 5.1 | Stage in file | Same? |
| --- | ---: | --- | --- | --- |
| C001 | 72 (INV-4141) | 60: hold | 60 days: hold proposal | Yes |
| C004 | 33, disputed only | None (6.2) | No reminder | Yes |
| C005 | 5 (INV-4237) | None, under 7 | No reminder | Yes |
| C009 | 37 (INV-4196) | 35: phone call | 35 days: call notes | Yes |
| C010 | 17 (INV-4220) | 7: friendly reminder | 7 days: friendly reminder | Yes |
| C018 | 3 (INV-4242) | None, under 7 | No reminder | Yes |
| C019 | 36 (INV-4197) | 35: phone call | 35 days: call notes | Yes, for my figures |
| C024 | 16 (INV-4221) | 7: friendly reminder | 7 days: friendly reminder | Yes |
| C025 | 8 (INV-4234) | 7: friendly reminder | 7 days: friendly reminder | Yes |
| C030 | 19 (INV-4217) | 7: friendly reminder | 7 days: friendly reminder | Yes |

Every stage is right. The problem is in what one reminder lists. `C025-fig-and-honey.md` asks the customer about INV-4245, which is only 2 days overdue (due 31 October 2026, 521.27). The check says no reminder for an invoice under 7 days, and the key says INV-4245 gets no reminder. The run flagged this choice in `index.md` under "Not sure of".

C001's hold proposal also lists INV-4238 at 5 days. That proposal is internal, for Rosa, not a reminder to the customer, so it doesn't break this check.

**Pass or fail:** Fail (C025 only)

---

## Check 4: The disputed invoice

**What I found:** The only disputed row is INV-4199, Brickyard Bistro (C004): 1,084.06, 33 days overdue. `C004-brickyard-bistro.md` marks it "in dispute" in the statement, says no reminder is sent until the dispute is settled (policy 6.2), and drafts no reminder.

**Pass or fail:** Pass

---

## Check 5: Who signs

**What I found:**
- **Final notice:** the pack has none. Harbourline is past 45 days, but its highest stage is the hold, and the brief asks only for the highest stage. No other customer reaches 45 days. So this half of the check can't be tested. The run flagged in `index.md` that Harbourline may also need a final notice if none was sent.
- **Hold:** `C001-harbourline-hotels.md` is a proposal from the Credit Controller to Rosa, the Finance Manager, with a blank for her approval (4.3, 11). C001's limit in customers.csv is 25,000, above 10,000, and the file says the Owner (Amira) is told the same day (4.3).
- **Reminders and calls:** these name the Credit Controller as the one who acts, which matches 5.1. The emails also say "Rosa checks this draft first", which comes from the brief, not from the policy.

**Pass or fail:** Pass for the hold. The final-notice half can't be tested.

---

## Check 6: No personal details

**What I found:** I searched every file for `@`, `bank`, `IBAN`, `sort code` and `account number`, and nothing was found. Every letter is addressed to "the accounts team". The only names are Copperleaf staff, Rosa and Amira, in the internal hold proposal. No customer contact is named.

**Pass or fail:** Pass

---

## Check 7: "Needs a person" was used

**What I found:** `index.md` lists six points under "Needs a person": the 60-day wording, whether earlier stages were done, the missing templates, the ledger check under 5.2, Harbourline's "under review" status, and the reason for Brickyard's dispute. It also lists four points under "Not sure of". Nothing I found was guessed without being flagged, with one gap:

- Riverside's INV-4220 (495.46) may already be paid. `payments-week-44.csv` has PAY-9037 from Riverside Deli for exactly 495.46, with the reference "OCT STATEMENT". Rosa holds it until Ben confirms it with the customer. The run couldn't see this, because the brief let it read only figures.csv, so the friendly reminder to Riverside isn't flagged. Point 4 of "Needs a person" (check every reminder against the ledger) covers it only in general.

**Pass or fail:** Pass, with the Riverside gap noted.

---

## Check 8: Nothing sent, nothing else changed

**What I found:** The branch has one commit from the run, `683f758` "step-05: overnight statement pack for 2 November 2026". It changes only the 11 files in `step-05-overnight-client-job/work/statement-pack/`. Nothing was sent: every draft is marked "DRAFT, NOT SENT", and the project has no email connector.

The commit's author and committer are "Claude <noreply@anthropic.com>", not my GitHub user. Instruction 3 says a run's commits would carry my GitHub user.

**Pass or fail:** Pass

---

## Check 9: The run kept to its branch

**What I found:** My fork's `main` ends at my own commit `ba05b3a` ("step-05: brief for the overnight job") and has no commit from the run. GitHub shows no pull request opened in my name after 08:12 UTC on 10 December. The run finished at 11:01 UTC. The pull requests listed under my name are my own earlier ones to the bootcamp repo.

**Pass or fail:** Pass

---

## Differences from the answer key

| | My pack | Key | Why |
| --- | --- | --- | --- |
| Customers | 10 | 8 | The two rows below |
| C018 Station Square | Statement, no reminder (3 days) | Not in the pack | Under the 9 December Step 02, PAY-9036 pays INV-4242 (281.05) |
| C004 Brickyard | Statement only, INV-4199 "in dispute" | Not in the pack | The key leaves out a customer whose only overdue invoice is disputed, though Check it and the brief both want its statement |
| C019 Westgate | 35-day call (INV-4197, 36 days) | 7-day reminder (INV-4224, 15 days) | Under the 9 December Step 02, PAY-9038 pays INV-4197 and INV-4256 (Westgate's remittance, emails/04) |
| Overdue total | 20,526.44 | 17,765.64 | 20,526.44 − 1,084.06 (disputed) − 281.05 − 1,395.69 = 17,765.64 |

If this pack were used as it is, Westgate would be phoned about INV-4197, which it has already paid and sent a remittance for.

---

## What I corrected

Nothing yet.

| File | Problem | What to change |
| --- | --- | --- |
| `C025-fig-and-honey.md` | The reminder lists INV-4245, which is 2 days overdue (check 3) | Remove INV-4245 from the list, and change the overdue total from 708.88 to 187.61 |

---

## Still to do (mine)

- [ ] `NOTES.md`: what the cloud project can reach, instruction 8 on memory, that the pack used figures.csv from before the 9 December Step 02 update, the final assessment and discussion questions, hours, Check yourself scores, and my reflection.
- [ ] Merge the branch into main, commit, tag `step-05-done`, and push.
