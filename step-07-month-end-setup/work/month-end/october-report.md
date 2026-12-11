# Copperleaf month-end receivables report (DRAFT)

Draft for Rosa. Nothing in this report has been sent to anyone.

- Run date: 2026-11-02
- Inputs: `copperleaf/invoices.csv`, `copperleaf/payments-week-44.csv`, `copperleaf/customers.csv`, `step-07-month-end-setup/work/month-end/corrections.csv` (5 confirmed rows)
- Policy: credit and collections policy, version 4.0
- Made by: `build_report.py`, following `instructions.md`

## Total open

**36,382.79** across 39 invoices: 35,298.73 in the age bands and 1,084.06 disputed.

## By age band

| Band (days overdue) | Total |
| --- | ---: |
| not yet due | 18,028.55 |
| 1-30 | 11,946.45 |
| 31-60 | 3,908.97 |
| 61-90 | 1,414.76 |
| over 90 | 0.00 |
| **Total in bands** | **35,298.73** |

## Disputed

Total disputed: **1,084.06**

- INV-4199, Brickyard Bistro, 1,084.06, 33 days past due

## Unallocated payments

Total unallocated: **1,917.76**

| Payment | Payer | Reference | Held | Why |
| --- | --- | --- | ---: | --- |
| PAY-9040 | Quarry Lane Café | INV-4122 | 152.91 | no exact match and no confirmed correction |
| PAY-9041 | KESTREL EVENTS LTD | KESTREL 2211 | 640.00 | no exact match and no confirmed correction |
| PAY-9036 | Station Square Kiosks | INV-4242 | 120.00 | left over after the confirmed corrections |
| PAY-9042 | Little Fern Café | INV-9999 | 212.40 | no exact match and no confirmed correction |
| PAY-9039 | Sunny Side Diner | INV-4215 | 792.45 | no exact match and no confirmed correction |

## Five largest balances against credit limits

| Customer | Balance | Credit limit | Used |
| --- | ---: | ---: | ---: |
| Harbourline Hotels Group (C001) | 10,211.79 | 25,000.00 | 41% |
| The Lantern Room (C015) | 6,484.91 | 7,000.00 | 93% |
| Westgate College Catering (C019) | 4,699.53 | 15,000.00 | 31% |
| Maple Court Care Home (C024) | 2,417.84 | 7,000.00 | 35% |
| Saltmarsh Inn (C007) | 2,157.01 | 10,000.00 | 22% |

## Accounts that meet the hold rule (policy 4.1)

- Harbourline Hotels Group (C001): an invoice 72 days overdue

A hold is proposed by Ben and approved by Rosa (policy 4.3). This list only shows who meets the rule.

## Invoices at the final-notice stage (45 to 60 days overdue)

- INV-4161, Harbourline Hotels Group, 1,115.12, 58 days overdue

Final notices are signed and sent by Rosa (policy 5.1). This report sends nothing.
