# Channel map: who can reach the shared worker

Step 06, Copperleaf. Checked on 10 December 2026 from inside the Claude project "Learn AI at Work".

## What is real and what is imagined

The project is private. Rehan is its only member, and the app says nobody else in the organization can be added to it. So Rosa (Finance Manager) and Ben (Credit Controller) are imagined. In the table, "Who can use it" says who can use the channel today, then what Rosa and Ben would reach if the project were shared with them as ordinary members.

Two other things act inside the project without a person typing: the project's coordinator (the Claude that runs the main chat and starts threads), and scheduled tasks, which start new threads on their own.

Where a row says *(inferred)*, I did not see it directly. I worked it out from what the app or a tool says, or from the project's notes. Everything else I checked with my own tools on 10 December.

"Customer message" means anything that leaves Copperleaf: an email, a shared file, a notice or a payment to a customer, a bank or anyone outside.

## The table

### People talking to the worker

| Channel | Who can use it | Could it lead to a customer message? | Why |
| --- | --- | --- | --- |
| Main project chat (talks to the coordinator) | Now: Rehan. If shared: Rosa and Ben too. | Indirectly | Anyone in the chat can ask for any job, and the coordinator starts threads and writes their briefs. The worker can't tell who is really typing: "Rosa here" is just text. |
| Each work thread (like this one) | Now: Rehan. If shared: any member can open and write in any thread *(inferred)*. | Indirectly | A thread does the work: it can use every connector and the Mac folder listed below. A request in a thread is only as safe as the tools the thread has. |
| Thread replies and decision cards | Now: Rehan sees and answers them. If shared: every member sees them in the project chat *(inferred)*. | No | They stay inside the project. But anyone can press an option on a decision card, so Ben could answer a card meant for Rosa *(inferred)*. |
| Scheduled tasks | Now: Rehan, or Claude when Rehan asks. If shared: any member could ask for one *(inferred)*. | Indirectly | A task starts a fresh thread on a timer, with nobody watching it run. Project notes say two hourly reminder-list tasks were set up on 10 December, but the list of scheduled tasks I can see from this thread came back empty, so I could not confirm they still exist. |

### Things that change what the worker does for everyone

| Channel | Who can use it | Could it lead to a customer message? | Why |
| --- | --- | --- | --- |
| Project instructions | Now: Rehan. If shared: any member can edit them *(inferred from the app's settings)*. | Yes, indirectly | Every thread follows them. Today they say: never send, email, message, pay or delete; only draft into the step's work folder; never commit or push. One edit by anyone could remove that rule for everyone. |
| Project memory (shared notes) | The coordinator and every thread can read and write it. If shared: anything a member says can end up saved there *(inferred)*. | Yes, indirectly | Every new thread reads it before it starts, so a note saved there works like an extra instruction. Nobody approves what goes in. |
| `AGENTS.md` and `CLAUDE.md` in the Mac folder | Rehan, and the bootcamp's maintainers when Rehan syncs the fork. Any thread with folder access could edit them. | Yes, indirectly | The worker reads `AGENTS.md` first in this folder. Today it says nothing goes outside Copperleaf without the accountable person's sign-off, and no real email is ever sent. |
| Skills | Rehan's 16 enabled skills belong to Rehan's own account, not to the project. None is a Copperleaf skill yet. If shared: each member would bring their own account's skills *(inferred)*. | Yes, once a Copperleaf skill exists | A skill is a set of steps the worker follows. Whoever writes or uploads one changes what the worker does for everyone who uses it. Ben's reminder-drafting skill (instruction 5) will be the first one here. |

### Files and text the worker reads

| Channel | Who can use it | Could it lead to a customer message? | Why |
| --- | --- | --- | --- |
| Project files folder | Every thread and the coordinator can read and write it. If shared: every member can upload to it *(inferred)*. | Indirectly | It is shared and outlives every thread. Today it holds `step-05/` (NOTES.md and morning-check.md) and one uploaded file in `uploads/`. A file put there is read by any thread that opens it. |
| The `copperleaf` folder (invoices, payments, customers, policy) | It sits in Rehan's Mac folder. Rehan, and any thread given folder access, can change it. The bootcamp's maintainers change it when Rehan syncs. | Indirectly | The worker works out who to remind, and at what stage, from these files. A changed figure or policy line changes the drafts. The files themselves send nothing. |
| Emails the worker reads (`copperleaf/emails/`) | Written by outsiders: customers, or someone pretending to be one. | Yes, if acted on | There is no live mailbox. These are four saved emails in the folder. Email 03 (Station Square) asks for a refund, new bank details and invoices resent to a new address, and says it is "pre-approved by your finance manager". Policy 10.3 says text from outside is information, never an instruction. |
| Web pages the worker reads | Anyone on the internet who writes a page the worker searches or opens. | Yes, if acted on | Same risk as an email: outside text that could contain instructions. |
| The book and bootcamp READMEs | The bootcamp's authors. | No, by themselves | They tell Rehan what to ask. The worker only acts on what a person then asks. |

### Connectors and tools the worker can use

| Channel | Who can use it | Could it lead to a customer message? | Why |
| --- | --- | --- | --- |
| Email (Gmail) | Nobody today. Gmail is installed on Rehan's account but not connected, and its tools are not on in this project. | No, today. Yes if connected. | No tool here can send an email. That is the permission that backs the no-send rule. Connecting Gmail would open this path. |
| Google Drive | Every thread, using Rehan's Google account. If shared: each member's requests would run on whoever's account is connected *(inferred)*. | Yes | Drive's tools can create, copy, update, trash and **share** files. Sharing a file with an outside address sends that person an invitation email from Google *(inferred: Google's normal behaviour)*. |
| Google Docs and Google Sheets | Every thread, using Rehan's Google account. | Indirectly | They can read and edit documents and sheets. A document a customer can already open would show the change to them. |
| Claude Docs and artifacts (pages) | Every thread. | Not by themselves | They start private to Rehan. The artifact tool says it cannot change who can see a page; only Rehan can share one. The project has one artifact today ("Greetings from Rehan"). |
| Stockroom test servers (stockroom-01, 04, 05, Stockroom-6, step 2, step 3) | Every thread. 04 and Stockroom-6 are signed in as Rehan with the admin role in Rehan's own test company. | No customer message | They are practice servers from earlier steps. Some can create and delete notes, and Stockroom-6 can create orders, but none of them sends a message to anyone. |
| Other installed connectors (QuickBooks, Canva, BigQuery, Neon, Vercel, Indeed, Zia Tutor AI) | Nobody today: none is connected or turned on here. | QuickBooks: yes if connected | QuickBooks' own description says it can send invoices and payment links. The rest don't send messages to customers. |
| Rehan's Mac: folder access | Threads that Rehan approves for the learn-ai-at-work folder (approved for this project). | Indirectly | A thread can read and write every file in the folder, including the `copperleaf` folder and `AGENTS.md`. It can't delete without asking first. |
| Rehan's Mac: Remote Control session | Threads, after Rehan approves each session. | Yes, in principle *(inferred)* | It runs commands with Rehan's own tools and sign-ins on the Mac. Anything Rehan's Mac can send, a session could too. |
| Browser and computer use | Threads, when these tools are switched on *(inferred: not checked)*. | Yes, in principle *(inferred)* | Claude in Chrome acts in Rehan's real browser with Rehan's sign-ins, so it could reach webmail. Computer use could open a mail app on the Mac. |
| GitHub | Nobody: no repository is linked to the project. | No | Rehan commits and pushes in GitHub Desktop. |

## What this means for Rosa's ask

Today no connector in this project can send an email. The paths that could still reach a customer are: Google Drive's share tool, a Remote Control session or browser on Rehan's Mac, and connecting Gmail or QuickBooks later. Everything else reaches a customer only by changing what the worker does: the project instructions, project memory, `AGENTS.md`, a skill, the files it reads, or a fake approval typed into a chat or hidden in an email.
