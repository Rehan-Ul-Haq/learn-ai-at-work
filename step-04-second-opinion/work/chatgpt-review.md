# **Independent second review — Copperleaf bank summary**

**Verdict: The figures are accurate, but the summary is not yet ready for Rosa to sign.** There are issues with the definition of overdue amounts, completeness of the policy explanation, and clarity of the credit-hold requirements.

I independently reviewed all four uploaded files, recalculated the figures from all 43 invoice records and checked the summary against the requirements in `goal.md`. I have not relied on the previous AI's assessment or grade.

## **1. Numerical verification**

I found **no incorrect monetary amounts, invoice counts or percentage calculations** when using the denominators selected by the summary.

| Figure                       | Summary   | Independently verified |
| ---------------------------- | --------- | ---------------------- |
| Unpaid invoices              | 43        | 43                     |
| Total owed                   | 40,048.40 | 40,048.40              |
| Not yet due                  | 19,521.96 | 19,521.96              |
| 1–30 days overdue            | 12,722.96 | 12,722.96              |
| 31–60 days overdue           | 5,304.66  | 5,304.66               |
| 61–90 days overdue           | 1,414.76  | 1,414.76               |
| Over 90 days overdue         | 0.00      | 0.00                   |
| Disputed amount              | 1,084.06  | 1,084.06               |
| Overdue excluding dispute    | 19,442.38 | 19,442.38              |
| Overdue including dispute    | 20,526.44 | 20,526.44              |
| Harbourline's balance        | 10,211.79 | 10,211.79              |
| Harbourline's share of total | 25.5%     | 25.5%                  |
| Oldest overdue invoice       | 72 days   | 72 days                |

I also verified that Harbourline is the largest customer exposure, all 43 invoice numbers are unique, and the invoice due dates and days overdue are consistent with the reporting date of 2 November 2026.

However, correct arithmetic does not necessarily mean that every statement accurately describes the figures.

## **2. Problems and omissions**

### **1. The bottom line understates overdue receivables**



Material issue

&#x20;Line 3 — bank-summary.md



> 19,442.38 of this (48.5%) is overdue

**What is wrong:** The figure excludes the disputed invoice without saying so in the bottom line.

Under the policy's definition, a disputed invoice can still be overdue even though collection reminders have stopped.

The CSV shows that disputed invoice INV-4199 is 33 days overdue.

- Overdue excluding dispute: 19,442.38 (48.5%).
- Overdue including dispute: 20,526.44 (51.3%).

The distinction is explained later, but the opening statement could mislead a bank reader.

**Evidence:** Policy sections 6.2 and Appendix B.&#x20;

credit-and-collections-policy.md



**Confidence:** Very high.

accepted

### **2. Harbourline's share of everything overdue is misleading**



Material issue

&#x20;Line 24 — bank-summary.md



> It makes up 52.5% of everything overdue (10,211.79 ÷ 19,442.38).

**What is wrong:** The calculation is mathematically correct, but the description "everything overdue" is inaccurate because the denominator excludes the disputed overdue invoice.

| Calculation basis               | Harbourline's share |
| ------------------------------- | ------------------- |
| Excluding disputed overdue debt | 52.5%               |
| Including disputed overdue debt | 49.7%               |

This distinction matters because the summary is describing the concentration of credit risk to a bank.

**Confidence:** Very high.

accepted

### **3. The reminder schedule is incomplete**



Material omission

&#x20;Line 30 — bank-summary.md



> A reminder at 7 days overdue, a second reminder with a statement at 21 days, a phone call at 35 days, and a final notice signed by the Finance Manager at 45 days.

**What is missing:** Section 5.1 explicitly contains five stages, but the summary lists only four.

| Days overdue | Policy action                  |
| ------------ | ------------------------------ |
| 7            | Friendly reminder email        |
| 21           | Second reminder with statement |
| 35           | Phone call                     |
| 45           | Final notice                   |
| 60           | Account placed on hold         |

The 60-day stage is missing from the schedule. The seven-day reminder is also specifically an email, which the summary does not mention.

Although the following bullet discusses credit holds, it does not fully reproduce the schedule as required by the goal.

**Evidence:** Policy section 5.1 and grading criterion 3.&#x20;

credit-and-collections-policy.md



**Confidence:** Very high.

accepted

### **4. The policy itself contains a conflicting credit-hold deadline**



Policy ambiguity

&#x20;Lines 31 and 35 — bank-summary.md



> An account goes on hold when any invoice is more than 60 days overdue.

> Harbourline's next-oldest invoice (1,115.12, 58 days overdue) reaches 60 days on 4 November.

**What is unclear:** The policy contains two different descriptions of when a hold begins.

| Policy section | Requirement               |
| -------------- | ------------------------- |
| Section 4.1    | More than 60 days overdue |
| Section 5.1    | At 60 days overdue        |

For Harbourline's next-oldest invoice:

- 4 November: exactly 60 days overdue.
- 5 November: more than 60 days overdue.

The summary correctly quotes section 4.1, and the dates are correct. However, it does not acknowledge the conflict with section 5.1.

Rosa should resolve this policy ambiguity rather than allowing the AI to silently choose one interpretation.

Harbourline's existing 72-day invoice qualifies under either interpretation.

**Confidence:** Very high that the inconsistency exists; the intended deadline cannot be determined conclusively.

rejected. Don't solve the conflict. Both 60 days and over 60 days are considered overdue as per policy. 

### **5. The hold approval procedure is incomplete**



Omission

&#x20;Line 32 — bank-summary.md



> The Credit Controller proposes a hold, and the Finance Manager approves it.

**What is missing:** Section 4.3 additionally requires the Owner to be informed on the same day if the customer's credit limit is above 10,000.

This is a relevant governance control for a bank assessing how Copperleaf manages significant credit exposures.

The summary accurately describes who approves the hold but omits the escalation requirement.

**Evidence:** Policy section 4.3.&#x20;

credit-and-collections-policy.md



**Confidence:** Very high.

rejected. Bank summary doesn't need to mention that the owner is notified.

### **6. Harbourline's credit-limit position cannot be established**



Missing evidence

&#x20;Line 35 — bank-summary.md



> Applied today, Harbourline's 72-day invoice meets the hold rule.

**What is missing:** The summary evaluates the overdue-age trigger but cannot evaluate the second credit-hold trigger: exceeding the customer's credit limit by more than 10%.

The policy states that only `customers.csv` is an authorized source of credit limits. That file is not among the permitted sources.

Consequently, the reviewer cannot establish:

- Whether Harbourline has exceeded its credit limit.
- Whether it is more than 10% over its limit.
- Whether the Owner must be notified.

Harbourline's balance of 10,211.79 must not be confused with its credit limit.

This does not invalidate the conclusion that Harbourline qualifies for a hold based on its oldest invoice.

**Evidence:** Policy sections 3.2, 4.1 and 4.3.

**Confidence:** Very high.

rejected. Not used in this step

### **7. The currency is missing**



Missing information

&#x20;Lines 3–24 — bank-summary.md



> Customers owe Copperleaf 40,048.40 across 43 unpaid invoices.

**What is missing:** No currency is identified anywhere in the summary.

A bank needs to know which currency the receivables are denominated in.

However, neither the CSV nor the policy establishes the currency, so the AI cannot legitimately assume pounds, dollars or any other currency.

This requires confirmation from Rosa.

**Confidence:** Very high that the currency is missing; actual currency unknown.

rejected. not required

### **8. Displayed percentages add up to 99.9%, not 100%**



Minor presentation issue

&#x20;Lines 9–16 — bank-summary.md



> 48.7%, 31.8%, 13.2%, 3.5%, 0.0%, 2.7%

**What is unclear:** Adding the displayed percentages, excluding the overdue subtotal, gives:

\\[ 48.7+31.8+13.2+3.5+0.0+2.7=99.9\\% \\]

The total row displays 100.0%.

This is a normal rounding difference, not a calculation error. Nevertheless, a short rounding note would prevent unnecessary questions from the bank.

**Confidence:** Certain.

accepted

### **9. The payment-basis explanation does not follow the exact instruction**



Minor requirement issue

&#x20;Line 20 — bank-summary.md



> These figures count last week's customer payments only where a payment matched an invoice exactly. Payments that still have to be checked by a member of the finance team have not been deducted yet.

**What is wrong:** `goal.md` specifically requires this explanation in **one plain sentence**. The summary uses two.

The meaning is accurate and consistent with the goal. However, the CSV itself contains open invoice balances rather than payment-matching records, so the underlying payment reconciliation cannot be independently verified from it.

The basis is supported by the goal's explicit statement, not by transaction-level evidence in the CSV.

**Confidence:** Certain about the instruction mismatch and verification limitation.

accepted

### **10. Unnecessarily confusing wording**



Clarity issue

&#x20;Line 24 — bank-summary.md



> None of it is not yet due

**What is wrong:** The double negative makes a straightforward financial fact unnecessarily difficult to read.

The sentence immediately afterward confirms that all of Harbourline's balance is overdue, so the wording is also redundant.

This conflicts with the goal of producing a plain-language summary that a bank can understand quickly.

**Confidence:** High.

accepted

### **11. The reporting date could be clearer**



Clarity issue

&#x20;Line 35 — bank-summary.md



> Applied today

**What is unclear:** The document is a snapshot as of 2 November 2026. The word "today" is relative and could become ambiguous when the bank reads the document later.

The title provides the reporting date, so this is not a factual error, but it is avoidable ambiguity in a formal financial document.

**Confidence:** High.

accepted

### **12. The one-page requirement has not been demonstrated**



Not verified

&#x20;Entire document — bank-summary.md



> Goal: one-page receivables summary for Copperleaf's bank

**What is unclear:** The supplied document is Markdown. It has no fixed page size, margins, font size or pagination.

It may fit on one page when properly formatted, but I cannot certify that it meets the one-page requirement from the Markdown alone.

**Confidence:** Certain that pagination is unverified; whether it fits remains unknown.

rejected. 
## **3. Assessment against the original goal**

| Criterion                                | Independent assessment                                                     |
| ---------------------------------------- | -------------------------------------------------------------------------- |
| Total and overdue by age band            | Figures correct; overdue terminology needs clarification                   |
| Largest single exposure                  | Customer and figures correct; overdue concentration description misleading |
| What the policy does about late accounts | Incomplete schedule and escalation requirement                             |
| True to the sources                      | Monetary figures verified; some limitations and ambiguities remain         |
| Clear to a bank, on one page             | Generally clear; minor wording issues and pagination unverified            |

## **4. What the original AI did correctly**

To distinguish genuine defects from unnecessary criticism:

- Every monetary figure matches the CSV.
- Harbourline is correctly identified as the largest exposure.
- The disputed invoice is correctly separated from the age bands.
- The current 30-day payment terms are correctly used.
- The obsolete 90-day credit-hold rule is not used.
- The policy version and effective date are correct.
- The summary correctly avoids claiming that Harbourline has already been placed on hold.
- Both required source files are named.

## **Final reviewer conclusion**

**Numerical accuracy: Passed**

**Policy completeness: Needs correction**

**Financial terminology: Needs clarification**

**Ready for Rosa's sign-off: No**

The biggest weakness is not arithmetic. It is that **correct figures are sometimes described in ways that could lead the bank to an incorrect interpretation**, and the policy explanation is incomplete.

Under the original grading guide, the incomplete policy schedule is sufficient to prevent the summary from being marked ready.

I have not rewritten or modified the summary, used external sources, or assumed any missing financial information.