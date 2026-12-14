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

## Build next, in this order (one feature per branch, merged and pushed)
| Order | ID | Feature | How it is verified |
|---|---|---|---|
| 1 | F08 | PR reviewer checklist (PLAYBOOK §7a.3) + CODEOWNERS | content tests + independent review |
| 2 | F17 | CONTRIBUTING.md author guide | content tests + independent review |
| 3 | F14 | CI workflow: lint, catalog --check, tests on every PR | workflow run on GitHub |
| 4 | F10/F11 | Token measurement tool: pairs.csv schema, price weighting, sign test, overhead | full lifecycle |
| 5 | F21 | Stop/go calculator from pulse totals, PR counts, measurements, findings | full lifecycle |
| 6 | F19 | Pulse form text + anonymous aggregation (≥5 rule) | tests + review |
| 7 | F20 | Incident route: issue template, revoke procedure for Cursor marketplace | content tests + review |
| 8 | F13 | INSTALL.md for Cursor (marketplace install), Confirm cells | content tests + review |
| 9 | F16 | Seed skills to 15–20 in Lane A | lint + reviewer checklist; running in Cursor needs people |
| 10 | F22 | Phase 2 sign-off package draft | content tests + review |

## Blocked on people (cannot be verified from here)
| ID | Needs |
|---|---|
| F01 | Real answers for preconditions.md (approved tool, AI program owner, Git space) — user |
| F15 | Branch protection on the GitHub repo — user's OK to change repo settings, and the company repo for the pilot |
| F18 | Co-authors measuring skills they did not write — people |
| F09 / F05 / F12 confirms | A skill created in Cursor's UI; Cursor layout; host type and rendering (H1–H3) — user / Cursor admins |
| F14 secret scanner | Which scanner Synopsys approves (§3 row 9) — security |

## Deferred by the playbook (Phase 3–4, only after the pilot passes stop/go)
F23 SSO portal, F24 registry database, F25 review queue with hash-bound approval, F26 aggregate telemetry, F27 MCP server and IDE integration, F28 BU packs, F29 quarterly hygiene report, F30 ratings in catalog. Building these now would contradict PLAYBOOK §5 ("only if the pilot passes") and ADR-004.
