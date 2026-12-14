# skillbook

A shared library of AI skills for everyday work: plain `SKILL.md` folders, reviewed like code, installed through the Cursor team marketplace. The aim is more done per person and fewer tokens spent per task. Nothing here is sold.

Status: pilot (Phase 1). Lane A subjects only (general work practice). See `CATALOG.md` for the skills available today.

## Start here
| You want to | Read |
|---|---|
| Find and install a skill | `CATALOG.md`, then `INSTALL.md` |
| Write or improve a skill | `CONTRIBUTING.md` |
| Report a problem with a skill | the skill's feedback link in `CATALOG.md`; for data or secrets, `docs/INCIDENTS.md` |
| Run or maintain the project, or brief an AI agent | `docs/MAINTAINING.md` |
| Work on this repo as an AI agent | `AGENTS.md` |
| Test the pilot inside Synopsys and collect the open answers | `docs/SNPS_HANDOFF.md` |
| Understand the program and its rules | `docs/PLAYBOOK.md`, `DECISIONS.md` |

## Quick check before a pull request
```
python scripts/skillbook.py lint
python scripts/skillbook.py catalog --check
python -m unittest discover -s tests
```
`main` is protected: changes arrive only by pull request, after the `gate` and `tests` checks pass.
