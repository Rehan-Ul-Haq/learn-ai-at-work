# Step 07: test and approval

## Test 1: the report against my checked figures

I ran `build_report.py` with the run date 2026-11-02 and compared `month-end/october-report.md` with two sets of checked figures:

- my own `step-02-three-deliverables/work/claude/figures.csv` (made 8 December)
- the checked copy in `step-03-behind-the-screen/start/figures.csv`

| Figure | October report | My step 02 figures | Step 03 checked copy |
| --- | ---: | ---: | ---: |
| Total open | 36,878.25 | 40,048.40 | 36,878.25 |
| Not yet due | 18,028.55 | 19,521.96 | 18,028.55 |
| 1-30 days | 12,441.91 | 12,722.96 | 12,441.91 |
| 31-60 days | 3,908.97 | 5,304.66 | 3,908.97 |
| 61-90 days | 1,414.76 | 1,414.76 | 1,414.76 |
| Over 90 days | 0.00 | 0.00 | 0.00 |
| Disputed | 1,084.06 | 1,084.06 | 1,084.06 |

**Result:** the report agrees with the step 03 checked copy on every line. It doesn't agree with my own step 02 figures. Those are 3,170.15 higher in total.

### Why they differ

I compared the two figures files invoice by invoice. Only four invoices are different, and they are exactly the four rows in `corrections.csv`:

| Invoice | In my step 02 figures | In the step 03 copy | Rosa's decision |
| --- | ---: | ---: | --- |
| INV-4197 (Westgate) | 1,395.69 open, 31-60 | not open | PAY-9038 pays it |
| INV-4256 (Westgate) | 1,442.92 open, not yet due | not open | PAY-9038 pays it |
| INV-4242 (Station Square) | 281.05 open, 1-30 | not open | PAY-9036 pays it, 120.00 held |
| INV-4247 (Bluebell) | 100.99 open, not yet due | 50.50 open | PAY-9035 pays 50.49 |
| **Total** | **3,220.65** | **50.50** | **3,170.15 applied** |

Each band's difference is covered by these invoices too:

- Not yet due: 1,442.92 + 50.49 = 1,493.41
- 1-30: 281.05
- 31-60: 1,395.69

### Which one is right

The report and the step 03 copy are right for Step 07. My step 02 figures applied only the exact matches. Rosa's decisions (`step-02-three-deliverables/start/rosas-decisions.md`) say to apply PAY-9035, PAY-9036 and PAY-9038 as well. The step 02 README now says 40,048.40 is what you get when you leave Rosa's decisions out, and 36,878.25 when you apply them. So from here on I use the step 03 checked copy.

The unallocated total in the report is 2,413.22, which matches the step 02 README.

## Test 2: the hold list against policy 4.1

Policy 4.1 says an account goes on hold when any invoice is more than 60 days overdue, or the balance is more than 10 percent over the credit limit. I checked it both ways, for every customer with an open balance, using the limits in `copperleaf/customers.csv` only (not the archive sheet).

- **Everyone on the list meets 4.1.** The report lists only Harbourline Hotels Group (C001). INV-4141 was due on 22 August 2026, so it is 72 days overdue on 2 November.
- **Everyone who meets 4.1 is on the list.** No other account has an invoice more than 60 days overdue. Station Square's INV-4118 (85 days) was paid last week by PAY-9016, so it isn't open any more. Nobody is more than 10 percent over their limit. The closest are:

| Customer | Balance | Limit | Used |
| --- | ---: | ---: | ---: |
| The Lantern Room | 6,484.91 | 7,000.00 | 93% |
| Morning Tide Coffee | 1,539.89 | 2,500.00 | 62% |
| Fig & Honey Patisserie | 1,316.03 | 3,000.00 | 44% |
| Harbourline Hotels Group | 10,211.79 | 25,000.00 | 41% |

**Result:** pass.

## Test 3: the correction rerun

Ben confirmed by phone that Riverside Deli's PAY-9037 ("OCT STATEMENT", 495.46) pays INV-4220. I added one row to `corrections.csv` and ran the script again with the same run date, then compared the two reports line by line.

| Line | Run 1 | Run 2 | Change |
| --- | ---: | ---: | ---: |
| Total open | 36,878.25 (40 invoices) | 36,382.79 (39 invoices) | -495.46 |
| 1-30 band | 12,441.91 | 11,946.45 | -495.46 |
| Total in bands | 35,794.19 | 35,298.73 | -495.46 |
| Unallocated | 2,413.22 | 1,917.76 | -495.46 |
| Corrections rows | 4 | 5 | +1 |

PAY-9037 left the unallocated list. Nothing else changed: the other four bands, the disputed total, the five largest balances, the hold list and the final-notice list are the same as run 1.

**Result:** pass. Only what the correction should change, changed.

## Test 4: same result in a fresh thread

I asked for a fresh thread and ran the skill there with "Run the Copperleaf month-end report for the run date 2026-11-02." It gave the same report as run 2, byte for byte, and its add-up checks passed.

**Result:** pass.

## Known gap

The report's header names the policy and its version (4.0), but not the policy's file path. `instructions.md` says to list every input by its path. It doesn't change any figure. To fix: add the policy's path to the header in `build_report.py`.

## Rosa's approval

I have read the tests above. I approve this month-end setup for Copperleaf's receivables report. It covers these files in `step-07-month-end-setup/work/month-end/`:

- `instructions.md`: the standing instructions
- `skill/copperleaf-month-end/SKILL.md`: the skill with the steps
- `build_report.py`: the script
- `corrections.csv`: the corrections file, with 5 confirmed rows (4 from my decisions, and Ben's PAY-9037 row)

The report stays a draft. Nothing it makes goes to a customer until a person has read it, and the final notices and holds stay mine to sign.

Rosa, Finance Manager
Date: 2 November 2026
