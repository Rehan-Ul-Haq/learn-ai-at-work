---
name: copperleaf-month-end
description: Run Copperleaf Supply's month-end receivables report for a given run date, following the standing instructions. Drafts only; never sends.
---

# Copperleaf month-end report

Use this when someone asks for Copperleaf's month-end receivables report.

## Steps

1. **Read the instructions.** Read `step-07-month-end-setup/work/month-end/instructions.md` and follow it. If anything below disagrees with it, the instructions win.
2. **Get the run date.** Use the run date the person gives you. If they don't give one, ask. Don't guess it.
3. **Run the script.** Run `step-07-month-end-setup/work/month-end/build_report.py` with the run date, for example `python3 build_report.py 2026-11-02`. It writes `october-report.md` in the same folder. Don't change the script, the inputs or `corrections.csv`.
4. **Check the totals add up.** In the report, check that:
   - the age bands add up to the "total in bands" line
   - the total in bands plus the disputed total equals the total open
   - the unallocated payments add up to the unallocated total
   - the top of the report gives the run date, the input files and the policy version

   If any of these fail, say so and stop. Don't fix the report by hand.
5. **List what needs a person.** Under the report, list for the person running it:
   - every unallocated payment, with its amount and why it was held
   - every account that meets the hold rule (Ben proposes, Rosa approves)
   - every invoice at the final-notice stage (Rosa signs and sends)
   - anything in the report's "Needs a person" section
6. **Stop.** Show the report and the list, then wait.

## Never

- Never send, email or message anyone, or contact a customer.
- Never apply a payment that isn't an exact match or a row in `corrections.csv`.
- Never change the Copperleaf files, the policy or `corrections.csv`.
