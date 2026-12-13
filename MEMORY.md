<!--
Durable runtime state log for this project. Strict format — no prose-only entries.
Full rules and entry schemas: see STATE_RULES.md.

Edit by replacing <placeholders>. Append new entries to Completed Steps;
never edit past entries. Move Pending -> In-Flight -> Completed as work progresses.
-->

## Project
- Name: skillbook
- Goal (one sentence): Ship a vendor-neutral, Git-backed, scanned AI-skill catalog ("Skill Hub") that any firm can pilot without admin rights and later buy or self-host.
- Started: 2026-12-13
- CLAUDE.md version: 2026-12-13 (initial, karpathy-guidelines + project rules)
- Repo: https://github.com/rishifrnds/skillbook (remote `origin`, empty at setup)
- Source of truth for requirements: research/skill-marketplace/PLAYBOOK.md (v0.2), LANDING_PAGE.md, VIDEOS.md, research/scrapy-findings.md

## Carry-forward from archives
No archives yet — first phase in progress.

## Completed Steps
<!-- Append-only. Newest at bottom. -->

- [P1-001] 2026-12-13T16:40:19Z  status: done
  what: Init git, state system (STATE_RULES, MEMORY, STATUS, DECISIONS, BLOCKERS, archive/INDEX, pre-commit hook), CLAUDE.md, extracted research, project dashboard
  artifacts: bbef030, CLAUDE.md, dashboard/index.html, research/skill-marketplace/
  next: P1-002

- [P1-002] 2026-12-13T17:05:00Z  status: done
  what: Recorded user decision: internal Synopsys productivity program, not monetized (ADR-003); resolves: BLK-001
  artifacts: (this commit), DECISIONS.md ADR-003, BLOCKERS.md
  next: P1-003

- [P1-003] 2026-12-13T17:05:00Z  status: done
  what: Synopsys playbook v0.3 drafted, review round 1 applied -> v0.4
  artifacts: (this commit), docs/PLAYBOOK.md, docs/reviews/round-1.md
  next: P1-004

- [P1-003-correction-of-P1-002] 2026-12-13T17:10:00Z  status: correction
  what: P1-002 and P1-003 artifacts "(this commit)" = 316f116
  corrects: P1-002, P1-003
  reason: SHA placeholder written before the commit existed

- [P1-004] 2026-12-13T17:10:00Z  status: done
  what: Playbook review rounds 2 (security, data, privacy, measurement) and 3 (goal fit, simplicity) applied -> v0.6
  artifacts: c95f292 (v0.5), (next commit) docs/PLAYBOOK.md v0.6, docs/reviews/round-2.md, round-3.md
  next: P1-005

- [P1-005] 2026-12-13T17:10:00Z  status: done
  what: Dashboard reworked for the internal Synopsys goal and playbook v0.6, republished (artifact version 1797181475-2cc3)
  artifacts: (next commit) dashboard/index.html, https://claude.ai/artifact/L7GQ8dyGSZgHDfTdbcvTns
  next: P1-006

## In-Flight Step
_(none — pick top of Pending to start)_

## Pending Steps
<!-- Ordered. Strip top and move to In-Flight when starting. Mirrors docs/PLAYBOOK.md v0.6 Phase 0. -->

1. [P1-006] User reads docs/PLAYBOOK.md v0.6 and signs off or asks for changes
2. [P1-007] Draft preconditions.md and the emails for §3 rows 1–3 (user sends them; Claude never sends)
3. [P1-008] templates/skill/ with scriptable tests/expected.md
4. [P1-009] scripts/skillbook.py lint (+ tests with a planted bad skill)
5. [P1-010] scripts/skillbook.py install <pack> with verify-first (+ tests)
6. [P1-011] PR template with the §7a checklist; CODEOWNERS; tag v0.1
7. [P1-012] measurements/pairs.csv schema and a script that applies the 7-of-8 sign test and price weighting
8. [P1-013] 3 Lane A example skills with saved-prompt baselines (user picks the tasks)

## Current Phase
Phase 1: Foundation + playbook Phase 0 kit (no-admin, local-first)

Exit criteria (each must be a concrete verifiable check):
- User sign-off on docs/PLAYBOOK.md v0.6 (message in session)
- `python scripts/skillbook.py lint` exits 0 on the example skills and non-zero on a planted bad skill (test output in MEMORY)
- `python scripts/skillbook.py install starter` copies the pack into a temp skills folder and `verify` detects a tampered file (test output)
- Sign-test script reproduces p ≈ 0.035 for 7 of 8 (test output)
- Tag v0.1 exists
