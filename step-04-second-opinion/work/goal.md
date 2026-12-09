# Goal: one-page receivables summary for Copperleaf's bank

**Goal.** Give Copperleaf's bank one page that shows, as of Monday 2 November 2026, what customers owe, how much is overdue, where the biggest risk sits, and how Copperleaf deals with late accounts. Rosa must be able to sign it knowing every figure is right.

**Sources (the only ones allowed).** `step-02-three-deliverables/work/claude/figures.csv` for the figures, and `copperleaf/policies/credit-and-collections-policy.md` (version 4.0) for the policy.

**Basis of the figures.** `figures.csv` applies only last week's payments that matched an invoice exactly. Payments still waiting for a person to check them are not applied. The summary must say this in one plain sentence.

## Grading guide

Grade each criterion 1 (not yet), 2 (meets) or 3 (exceeds). The summary is ready only when every criterion is at least 2. A wrong figure or a wrong policy claim makes that criterion a 1, whatever else is good.

| # | Criterion | 1: not yet | 2: meets | 3: exceeds |
| --- | --- | --- | --- | --- |
| 1 | **Total and overdue, by age band** | A figure is missing or doesn't match `figures.csv`, or the bands don't add up to the total. | Total owed, overdue total and every band (not yet due, 1–30, 31–60, 61–90, over 90) match `figures.csv` and add up. The disputed invoice is shown on its own line, not inside a band. | As 2, plus overdue as a share of the total, and a one-line note on what the disputed amount is. |
| 2 | **Largest single exposure** | No customer named, or the wrong one or wrong amount. | Names the customer that owes most, with its balance from `figures.csv`. | As 2, plus its share of the total and how old its oldest invoice is. |
| 3 | **What the policy does about late accounts** | A policy claim is wrong, missing or uncited. | States the reminder schedule (5.1), the hold rule (4.1) and that disputed invoices aren't chased (6.2), each cited to its section. | As 2, plus who approves a hold (4.3), and how the policy applies today to the largest exposure. |
| 4 | **True to the sources** | Any figure or fact that can't be traced to `figures.csv` or the policy, or an unlabelled assumption. | Every figure and claim traces to the two sources. The basis sentence is there. A "Sources" line names both files. | As 2, plus every derived figure (a share or a sum) can be re-done from the page alone. |
| 5 | **Clear to a bank, on one page** | Over a page, or uses internal words a bank would need explained (payment IDs, "needs a person", staff first names without roles, file names in the body). | Fits one page. Plain words, any term defined once, roles named ("Finance Manager", not just "Rosa"). | As 2, plus it leads with a two-line bottom line, and a reader can find any figure in under a minute. |
