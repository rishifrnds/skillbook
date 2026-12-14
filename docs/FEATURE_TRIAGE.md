# Feature triage (14 Dec 2026)

What can be built and verified from this machine, what is blocked on people outside it, and what the playbook defers on purpose. IDs match the control room.

## Done
| ID | Feature | State |
|---|---|---|
| F02 | Repo layout | implemented |
| F03 | Skill template | implemented |
| F04 | Registry schema | verified (lint tests) |
| F05 | Lint gate (+CR1 catalog-text rule) | verified, sign-off CONDITIONAL (Cursor confirm items) |
| F06 | Token counts, near-duplicates | verified |
| F09 | 3 Lane A sample skills | implemented (lint-clean; running them in Cursor needs the user) |
| F12 | Catalog | verified, sign-off PASS |

## Done since (14 Dec 2026)
| ID | Feature | State |
|---|---|---|
| F08, F17 | Reviewer checklist + CODEOWNERS; CONTRIBUTING.md | implemented |
| F14 | CI: gate from main, tests on Linux and Windows | verified (push and pull-request paths) |
| F10/F11, F21 | Measure tool; stop/go calculator | verified |
| F19, F20 | Pulse form; incident route | verified (content tests + review) |
| F13, F16, F22 | INSTALL.md; 15 seed skills; sign-off package draft | implemented (need Cursor runs or pilot data) |
| F15 | Branch protection on main | verified (code-owner review deferred) |
| DOC | AGENTS.md, README.md, docs/MAINTAINING.md | implemented |

## Next (agent-ready, small)
| ID | Task | How it is verified |
|---|---|---|
| FIX-HOOK | `tooling/pre-commit` judges a commit by the previous commit's message (reads COMMIT_EDITMSG in pre-commit); move the message checks to a `commit-msg` hook, and drop its `--no-verify` suggestion | a test repo: a `docs:` commit after a `step:` commit is not blocked; a `step:` commit without MEMORY/STATUS is |
| FIX-STOPGO-HELP | `stopgo --help` exits 2 because main catches SystemExit | subprocess test: `--help` exits 0 |

## Blocked on people (cannot be verified from here)
| ID | Needs |
|---|---|
| F01 | Real answers for preconditions.md (approved tool, AI program owner, Git space) — user |
| F15b | Required code-owner review (needs co-author handles) and the same protection on the company Git host |
| F18 | Co-authors measuring skills they did not write — people |
| F09 / F05 / F12 confirms | A skill created in Cursor's UI; Cursor layout; host type and rendering (H1–H3) — user / Cursor admins |
| F14 secret scanner | Which scanner Synopsys approves (§3 row 9) — security |

## Deferred by the playbook (Phase 3–4, only after the pilot passes stop/go)
F23 SSO portal, F24 registry database, F25 review queue with hash-bound approval, F26 aggregate telemetry, F27 MCP server and IDE integration, F28 BU packs, F29 quarterly hygiene report, F30 ratings in catalog. Building these now would contradict PLAYBOOK §5 ("only if the pilot passes") and ADR-004.
