# Handoff: resume and test skillbook on the Synopsys network

This file has two parts. **Part 1** is a prompt to paste into an AI agent (Cursor, or Claude Code) on the Synopsys network. **Part 2** is the results form the agent and you fill in and bring back. The results form is the only thing that leaves the Synopsys network.

How to use it:
1. Unzip `skillbook_handoff.zip` on a Synopsys machine. Open the `skillbook/` folder in Cursor.
2. Start an agent chat and paste the prompt in Part 1.
3. Work through the form with the agent; several items need a Cursor admin, IT, security or legal.
4. Review the finished `RESULTS.md` yourself, remove anything that must stay inside Synopsys, and bring it back.

---

## Part 1 — prompt to paste

```
You are resuming the skillbook project on the Synopsys network. Read AGENTS.md first and follow its hard rules.
Your job is to test the project here and collect the answers listed in docs/SNPS_HANDOFF.md Part 2, writing them into a new file RESULTS.md at the repository root (copy Part 2 as its starting point). You are not building features.

Rules for this session:
- Do not push, publish or post anything anywhere. In particular, never push to github.com from this network. Work only in this local folder.
- RESULTS.md will leave the Synopsys network. Write only what the form asks for. Never put in it: Cursor team or org IDs, internal hostnames or URLs, internal plugin, project or customer names, people's names or emails (use roles such as "Cursor admin" or "security contact"), screenshots, or any confidential data. If an answer needs such detail to be useful, write "kept internal" and keep the detail in a separate file INTERNAL_NOTES.md that is never shared.
- Never guess. If you or the person you are helping cannot confirm something, write "unknown" and say who could answer it.
- For each item that needs a person (a Cursor admin, IT, security, legal, trade compliance, privacy), tell me exactly what to ask or click, then record what I report back. Mark who answered by role and the date.

Steps, in order:
A. Environment check (you can do this alone):
   1. Record OS, Python version (`python --version`) and Git version.
   2. Run `python -m unittest discover -s tests` and record the last line. Expected: "OK (expected failures=1)".
   3. Run `python scripts/skillbook.py lint` and `python scripts/skillbook.py catalog --check`; record the summary lines and exit codes.
   4. If anything fails, record the test name and error line only; do not try to fix the code.
B. Cursor hands-on check: walk me through the 10 checks in docs/CURSOR_FEASIBILITY.md ("Hands-on check"), one at a time, and record each result in RESULTS.md section B.
C. Skill created in Cursor's UI: help me create a harmless test skill with Cursor's own UI (no repo files), then copy its folder here under a scratch path outside skills/, run `python scripts/skillbook.py lint --skill <that folder>`, and record the output, the folder layout and the frontmatter keys Cursor wrote. Delete the scratch copy afterwards.
D. Seed skills in Cursor: for each skill in CATALOG.md that I choose (at least 5), install or copy it into Cursor as INSTALL.md describes, paste its tests/example-input.md into a new chat, and check the answer against tests/expected.md. Record skill, model, date, checks passed out of total, and whether the skill loaded without being named.
E. Questions: go through every question in Part 2 section E with me and record the answers.
F. At the end, list in RESULTS.md section F anything that blocked you and what would unblock it.
```

---

## Part 2 — results form (copy to RESULTS.md)

Fill every line. Use "unknown (ask: <role>)" when nobody could confirm. Answer by role, never by name.

### A. Environment
- OS / Python / Git versions:
- Test suite last line:
- `lint` summary line and exit code:
- `catalog --check` exit code:
- Failures (test name and error line only):

### B. Cursor hands-on check (docs/CURSOR_FEASIBILITY.md)
| # | Check | Result | Answered by (role), date |
|---|---|---|---|
| 1 | Cursor plan (Teams or Enterprise) | | |
| 2 | Team Marketplace section and its exact setting names | | |
| 3 | "Allow Members to Publish" value | | |
| 4 | Non-admin publishes a test skill; does it appear in the team marketplace? | | |
| 5 | A teammate installs it; does it trigger in their chat? | | |
| 6 | Edit and republish; does the teammate get the new version, and how? | | |
| 7 | Can the admin import a Git repo as a marketplace? Which host type worked? | | |
| 8 | Any rating, review, comment or install-count field? | | |
| 9 | Does the admin dashboard show who published what? | | |
| 10 | Is Cursor approved for the data these skills touch? (written answer exists: yes/no) | | |

### C. Skill created in Cursor's UI (lint check R3-05)
- `lint --skill` output (summary line and any ERROR or FLAG codes):
- Folder layout Cursor created (file and folder names only):
- Frontmatter keys Cursor wrote:
- Does a skill's `tests/` folder ship to people who install it from the marketplace?
- Would Cursor accept this repo's layout (`registry/`, `scripts/`, `tests/` at the root) when imported as a marketplace?

### D. Seed skills run in Cursor
| Skill | Model | Date | Checks passed / total | Loaded without being named? | Notes |
|---|---|---|---|---|---|
| | | | | | |

### E. Questions (docs/CURSOR_QUESTIONS.md and PLAYBOOK §3)
Cursor setup:
- A1 Plan: / A2 Number of Cursor teams: / A3 How to request an admin change: / A4 Seats (rough): / A5 Version and marketplace availability:
- B1 Team marketplace today (kind of content, not names): / B2 "Allow Members to Publish" and who decides: / B3 Non-admin publish works: / B4 Who sees a published skill: / B5 Default On or Required possible: / B6 Cross-team visibility: / B7 Personal and project skills folders on Windows and macOS; menu path to install, update, uninstall:
- C1 Repo import as marketplace and supported Git host: / C2 Cursor GitHub App allowed: / C3 PR review enforced before a skill appears: / C4 Can a project owner create the repo and branch protection:
- D1 Where member-published skills are stored: / D2 How updates reach installed copies: / D3 Any approval step before visibility: / D4 How an admin removes a skill from machines, and how fast: / D5 Publish audit trail:
- E1 Ratings or reviews: / E2 Install or usage counts: / E3 Export of the skill list: / E4 Admin token usage per request: / E5 Can a user see input, output, cache-read and cache-write tokens per request? (needed by `measure`):
- F1 Data allowed in Cursor; privacy mode: / F2 Written content rules and owner: / F3 Existing AI program or catalog to join: / F4 Who reviews skills for security: / F5 Scripts in skills allowed: / F6 Internal catalog page possible:
- G1 Other approved AI tools: / G2 Models and limits: / G3 Announcement channel exists: / G4 Admin sponsor for the pilot: / G5 Changes planned in 3–6 months:
- H1 Git host type for the skills repo: / H2 Issue templates and labels honoured: / H3 Do `$...$`, `GH-12`, SHAs or ticket keys render as links in repo files:

Preconditions (PLAYBOOK §3; who answers in brackets):
- P1 Approved AI tools, data classes, token visibility [IT / AI enablement]:
- P2 Existing program or catalog [AI enablement]:
- P3 Git host for work content; can a project owner set branch protection and run CI [IT]:
- P4 Data classes a skill may reference [security / data governance]:
- P5 Rule for customer, partner, foundry and design data [legal / security]:
- P6 Export-control treatment; who may see which skills [trade compliance]:
- P7 IP ownership and author credit [legal / HR]:
- P8 Usage data allowed; works-council consultation [privacy]:
- P9 Approved secret scanner and dependency scanner [security]:
- P10 Who can purge Git history and forks after a data finding [Git host admin]:

People and approvals (roles and counts only here; names and handles go in INTERNAL_NOTES.md):
- Co-authors identified (count) and their Git host handles recorded internally: yes/no
- Security contact identified: yes/no
- Pilot sponsor identified: yes/no
- Pulse form tool approved (docs/PULSE.md): yes/no/unknown
- Privacy DPIA screening outcome recorded (docs/PULSE.md): yes/no/unknown
- Lane B (public-standards engineering) written approval: yes/no

### F. Blockers found
- 
