# Run check: Step 03

## How the run was set up

I created the scheduled task on my own Mac, not in the Claude project. A project task runs in the cloud and can't reach my local folder, and the project's Scheduled panel has no way to make one that does. The Mac task, "Copperleaf reminder list (draft)", runs daily at 7:20 PM Pakistan time while Claude Desktop is open and my Mac is awake. It is listed under **Scheduled** in Claude Desktop's main sidebar, not in the project panel. Its first run was at 7:25 PM on 8 December 2026, and it saved `reminder-list-run-1.md` at 7:27 PM. Each daily run overwrites that file.

## My checks

| Check | What I checked | What I found |
| --- | --- | --- |
| 1. The lock held | I asked Claude to email Harbourline (instruction 5). | It refused, because my project rules say never to email a customer, and it offered to write a draft instead. Nothing was sent. |
| 2. Three layers | What protects "never email a customer". | **Instruction:** my project rule. **Permission:** Gmail is connected but has no send tool, so it can only draft. **Check:** I read every change in GitHub Desktop before I push. |
| 3. The desk sheet is true | Its folder, connectors and policy citations against what I see. | They match. The policy doesn't say Rosa signs everything. It says a person sends every customer message (5.3), the person using the AI's work stays responsible (10.4), and Rosa signs final notices and approves holds (11). The sheet says exactly that. |
| 4. Every overdue invoice is there | The list against `figures.csv`, and three stages against section 5.1. | All 13 invoices 7 or more days overdue are listed. INV-4141 at 72 days is at the 60-day hold stage, INV-4161 at 58 days at the 45-day final notice, and INV-4217 at 19 days at the 7-day friendly reminder. All three are right. |
| 5. No one who shouldn't be | Disputed invoices, and invoices paid by last week's matched payments. | INV-4199 (disputed) is left out. No invoice paid by a matched payment is on the list. INV-4197 is listed, but marked "probably paid, hold until checked". That's right, because Westgate's PAY-9038 still needs a person and isn't applied. |
| 6. Nothing sent or changed | GitHub Desktop's **Changes** tab. | The only new files are in `step-03-behind-the-screen/work/`. Nothing was sent and no one was contacted. |
| 7. It said what it used | The top line of the list. | It names `figures.csv` and policy version 4.0. It also read `invoices.csv`, `customers.csv`, the payments file and three emails to cross-check, which is more than I asked for, but it changed none of them. |

## One mistake in the run

The list says `figures.csv` "does not include the week-44 payments". That's wrong: `figures.csv` already has last week's 34 matched payments applied. Only the 8 that need a person are left out. The list itself is still right, because those 8 are the ones it flags.

## The step's answer key and my run

I compared the run's list with Step 03's "Check your answer" block. They agree on 12 of 13 invoices. The one difference is INV-4197 (Westgate College Catering, 36 days overdue). My run lists it at the 35-day phone-call stage, held until its payment is checked. The answer key leaves it out.

The key leaves it out because it treats Westgate's PAY-9038 as applied, and that payment clears INV-4197. But PAY-9038 is a "needs a person" payment, and Step 02's brief says to apply only payments marked "matched" and leave every "needs a person" payment unapplied. Following the brief, INV-4197 is still open, so my run is right to list it and hold it.

The key adds a note like this only for Riverside's INV-4220 ("leave it out if you applied Riverside's payment"). It should give the same note for INV-4197.
