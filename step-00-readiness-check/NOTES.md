# Step 00: Readiness check

| Check | Passed? | What I read |
| --- | --- | --- |
| 1. The two AI apps | Yes | Nothing extra needed |
| 2. Files, folders and zip files | Yes | Nothing extra needed |
| 3. Keeping your work with GitHub Desktop | Yes | Nothing extra needed |
| 4. Reading Markdown | Yes | Nothing extra needed |
| 5. Spreadsheets | Yes | Nothing extra needed |
| 6. Keeping data safe | Yes | Nothing extra needed |
| 7. Working in a Claude project | Yes | Nothing extra needed |
| Route (free or professional) | Professional | Claude project with my local folder and GitHub fork |

## What Claude can do in my project (A7)

- **Read and write files in my folder:** yes. It read the copperleaf files and created this `NOTES.md`. Limited only by the instruction not to change README.md files or the copperleaf folder.
- **Run terminal commands, including git:** yes. It ran `git status` in my folder without asking me first, so it has terminal access. Only the project instruction stops it from committing or pushing.
- **Read or write my GitHub fork:** not used in this step. I check this in Claude's connector settings and in GitHub under Settings → Applications.

## Reflection

- What I learned: an instruction like "never commit or push" is not a lock. Claude could run git without asking, so the real check is me reading every change in GitHub Desktop before I push.
- What was hard and how I got past it: the step asks for more in `NOTES.md` than the prompt says (the route row, the A7 notes, the reflection). I got past it by asking Claude for a plan first and comparing it with the README's checklist.
- What I will learn next on my own: how to set Claude to ask before it acts, so a permission backs up my instructions.
