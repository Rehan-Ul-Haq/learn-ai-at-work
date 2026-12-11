"""Build Copperleaf's month-end receivables report.

Follows work/month-end/instructions.md. Run it with the run date, for example:
    python3 build_report.py 2026-11-02
"""

import csv
import sys
from collections import defaultdict
from datetime import date
from decimal import Decimal
from pathlib import Path

HERE = Path(__file__).resolve().parent
# The repo root is three folders up, so the script finds the same files wherever it is run from.
ROOT = HERE.parents[2]

INVOICES = ROOT / "copperleaf/invoices.csv"
PAYMENTS = ROOT / "copperleaf/payments-week-44.csv"
CUSTOMERS = ROOT / "copperleaf/customers.csv"
POLICY = ROOT / "copperleaf/policies/credit-and-collections-policy.md"
CORRECTIONS = HERE / "corrections.csv"
REPORT = HERE / "october-report.md"

BANDS = ["not yet due", "1-30", "31-60", "61-90", "over 90"]


def money(text):
    # Decimal, not float, so totals agree to the cent with a hand check.
    return Decimal(text.strip() or "0")


def fmt(amount):
    return f"{amount:,.2f}"


def read_csv(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def policy_version():
    # The report must say which policy it used, so read the version from the policy itself.
    for line in POLICY.read_text(encoding="utf-8").splitlines():
        if line.startswith("| Version |"):
            return line.split("|")[2].strip()
    return "unknown"


def band(days):
    if days <= 0:
        return "not yet due"
    if days <= 30:
        return "1-30"
    if days <= 60:
        return "31-60"
    if days <= 90:
        return "61-90"
    return "over 90"


def main():
    if len(sys.argv) != 2:
        sys.exit("Give the run date, for example: python3 build_report.py 2026-11-02")
    run_date = date.fromisoformat(sys.argv[1])

    customers = {c["customer_id"]: c for c in read_csv(CUSTOMERS)}
    invoices = read_csv(INVOICES)
    payments = read_csv(PAYMENTS)
    corrections = read_csv(CORRECTIONS)

    # What is still owed on each invoice, before this week's payments.
    owed = {}
    for inv in invoices:
        if inv["status"] in ("Open", "Disputed"):
            left = money(inv["amount"]) - money(inv["amount_paid"])
            if left > 0:
                owed[inv["invoice_no"]] = left
    by_no = {inv["invoice_no"]: inv for inv in invoices}

    confirmed = defaultdict(list)
    for row in corrections:
        confirmed[row["payment_id"]].append(row)

    unallocated = []  # (payment, amount held, reason)
    warnings = []

    for pay in payments:
        amount = money(pay["amount"])

        # A person's confirmation wins over matching, because it is the only way a split
        # or a part payment can be applied (policy 8.1).
        if pay["payment_id"] in confirmed:
            used = Decimal("0")
            for row in confirmed[pay["payment_id"]]:
                inv_no, part = row["invoice_no"], money(row["amount"])
                if inv_no not in owed or part > owed[inv_no]:
                    # Never push an invoice below zero; a person must look at it.
                    warnings.append(f"{pay['payment_id']}: correction for {inv_no} ({fmt(part)}) "
                                    "is more than is open on it, so it was not applied.")
                    continue
                owed[inv_no] -= part
                used += part
            if amount - used > 0:
                unallocated.append((pay, amount - used, "left over after the confirmed corrections"))
            continue

        # Exact match only: the reference names one open invoice, the payer is that
        # invoice's customer, and the amount is exactly what is still owed.
        inv_no = pay["reference"].strip()
        inv = by_no.get(inv_no)
        if (inv and inv["status"] == "Open" and inv_no in owed
                and customers.get(inv["customer_id"], {}).get("name") == pay["payer_name"].strip()
                and amount == owed[inv_no]):
            owed[inv_no] = Decimal("0")
        else:
            unallocated.append((pay, amount, "no exact match and no confirmed correction"))

    # Age what is left as of the run date.
    open_rows = []
    disputed_rows = []
    for inv_no, left in owed.items():
        if left <= 0:
            continue
        inv = by_no[inv_no]
        days = (run_date - date.fromisoformat(inv["due_date"])).days
        row = {"inv": inv, "left": left, "days": days}
        # Disputed invoices stay out of the bands, so the bands show only what can be chased.
        (disputed_rows if inv["status"] == "Disputed" else open_rows).append(row)

    band_totals = {b: Decimal("0") for b in BANDS}
    for r in open_rows:
        band_totals[band(r["days"])] += r["left"]
    banded_total = sum(band_totals.values(), Decimal("0"))
    disputed_total = sum((r["left"] for r in disputed_rows), Decimal("0"))
    # Total open is everything still owed, so it includes disputed invoices even though the bands don't.
    total_open = banded_total + disputed_total
    unallocated_total = sum((a for _, a, _ in unallocated), Decimal("0"))

    # Balance means everything a customer owes, disputed or not (policy, Appendix B).
    balance = defaultdict(lambda: Decimal("0"))
    oldest = defaultdict(int)
    for r in open_rows + disputed_rows:
        cid = r["inv"]["customer_id"]
        balance[cid] += r["left"]
        oldest[cid] = max(oldest[cid], r["days"])

    def name(cid):
        return customers.get(cid, {}).get("name", cid)

    def limit(cid):
        return money(customers.get(cid, {}).get("credit_limit", "0"))

    top5 = sorted(balance, key=lambda c: balance[c], reverse=True)[:5]

    # Policy 4.1: more than 60 days overdue, or more than 10 percent over the limit.
    holds = []
    for cid in sorted(balance, key=name):
        reasons = []
        if oldest[cid] > 60:
            reasons.append(f"an invoice {oldest[cid]} days overdue")
        if limit(cid) > 0 and balance[cid] > limit(cid) * Decimal("1.10"):
            reasons.append(f"balance {fmt(balance[cid])} is more than 10% over the limit {fmt(limit(cid))}")
        if reasons:
            holds.append((cid, reasons))

    # Final notice is due from 45 days; past 60 the account is on hold instead.
    # Disputed invoices are not chased (policy 6.2).
    final_notice = sorted((r for r in open_rows if 45 <= r["days"] <= 60), key=lambda r: -r["days"])

    out = []
    out.append("# Copperleaf month-end receivables report (DRAFT)")
    out.append("")
    out.append("Draft for Rosa. Nothing in this report has been sent to anyone.")
    out.append("")
    out.append(f"- Run date: {run_date.isoformat()}")
    out.append("- Inputs: `copperleaf/invoices.csv`, `copperleaf/payments-week-44.csv`, "
               "`copperleaf/customers.csv`, `step-07-month-end-setup/work/month-end/corrections.csv` "
               f"({len(corrections)} confirmed rows)")
    out.append(f"- Policy: credit and collections policy, version {policy_version()}")
    out.append("- Made by: `build_report.py`, following `instructions.md`")
    out.append("")
    out.append("## Total open")
    out.append("")
    out.append(f"**{fmt(total_open)}** across {len(open_rows) + len(disputed_rows)} invoices: "
               f"{fmt(banded_total)} in the age bands and {fmt(disputed_total)} disputed.")
    out.append("")
    out.append("## By age band")
    out.append("")
    out.append("| Band (days overdue) | Total |")
    out.append("| --- | ---: |")
    for b in BANDS:
        out.append(f"| {b} | {fmt(band_totals[b])} |")
    out.append(f"| **Total in bands** | **{fmt(banded_total)}** |")
    out.append("")
    out.append("## Disputed")
    out.append("")
    out.append(f"Total disputed: **{fmt(disputed_total)}**")
    out.append("")
    for r in disputed_rows:
        out.append(f"- {r['inv']['invoice_no']}, {name(r['inv']['customer_id'])}, {fmt(r['left'])}, "
                   f"{r['days']} days past due")
    out.append("")
    out.append("## Unallocated payments")
    out.append("")
    out.append(f"Total unallocated: **{fmt(unallocated_total)}**")
    out.append("")
    out.append("| Payment | Payer | Reference | Held | Why |")
    out.append("| --- | --- | --- | ---: | --- |")
    for pay, amt, why in unallocated:
        out.append(f"| {pay['payment_id']} | {pay['payer_name']} | {pay['reference']} | {fmt(amt)} | {why} |")
    out.append("")
    out.append("## Five largest balances against credit limits")
    out.append("")
    out.append("| Customer | Balance | Credit limit | Used |")
    out.append("| --- | ---: | ---: | ---: |")
    for cid in top5:
        used = f"{balance[cid] / limit(cid) * 100:.0f}%" if limit(cid) else "no limit"
        out.append(f"| {name(cid)} ({cid}) | {fmt(balance[cid])} | {fmt(limit(cid))} | {used} |")
    out.append("")
    out.append("## Accounts that meet the hold rule (policy 4.1)")
    out.append("")
    if holds:
        for cid, reasons in holds:
            out.append(f"- {name(cid)} ({cid}): {'; '.join(reasons)}")
    else:
        out.append("None.")
    out.append("")
    out.append("A hold is proposed by Ben and approved by Rosa (policy 4.3). This list only shows who meets the rule.")
    out.append("")
    out.append("## Invoices at the final-notice stage (45 to 60 days overdue)")
    out.append("")
    if final_notice:
        for r in final_notice:
            out.append(f"- {r['inv']['invoice_no']}, {name(r['inv']['customer_id'])}, {fmt(r['left'])}, "
                       f"{r['days']} days overdue")
    else:
        out.append("None.")
    out.append("")
    out.append("Final notices are signed and sent by Rosa (policy 5.1). This report sends nothing.")
    if warnings:
        out.append("")
        out.append("## Needs a person")
        out.append("")
        for w in warnings:
            out.append(f"- {w}")
    out.append("")

    REPORT.write_text("\n".join(out), encoding="utf-8")
    print(f"Wrote {REPORT}")


if __name__ == "__main__":
    main()
