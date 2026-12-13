# Review round 3 — goal fit, simplicity, consistency (on v0.5)

Reviewer: independent plan-architect agent, 13 Dec 2026. Verdict: safety core sound, but the pilot was too heavy and too narrow to prove value.

| # | Sev | Problem | Fixed in v0.6 |
|---|---|---|---|
| 1 | High | Pilot tooling (4 scripts, 2 shells, manifest) unowned and unscheduled | One `skillbook.py`; Phase 0 step 1 kit, tag v0.1; Git replaces the manifest |
| 2 | High | 16-field registry; `approved_commit` circular; `status` duplicates Git | Pilot fields cut to owner, backup, domain, verified, capabilities |
| 3 | High | Allowlist starves the value case for R&D | Lane B public-standards engineering on one written answer |
| 4 | High | Phase 1 produced no measured evidence; pilot metrics met by seeding | Co-authors measure 3 more skills; ≥4 passing skills in go criteria; §11 targets fixed |
| 5 | High | Token metric underspecified; no company-level claim | Price-weighted tokens, no-usage fallback, mis-trigger overhead, cost-per-task claim |
| 6 | Med | No packs until Phase 4; "install everything" | `packs/`, description token budget, near-duplicate flag |
| 7 | Med | Roles contradict repo settings | Co-authors + security contact are CODEOWNERS with write; revocation same-day |
| 8 | Med | Productivity never gate-capable; minutes diary heavy | Human turns in paired runs; scripted grading first; 3 tasks |
| 9 | Med | Sequencing and term inconsistencies | Sponsor by week 4, rows 4–10 before week 0, 90 days everywhere, "rerun once", denominator, roles defined |
| 10 | Med | Phase 0 not followable in one sitting | Phase 0 scope note, outputs list, step 5 split into bullets |
| 11 | Low | Controls overreach (other skill sources, weekly verify chore) | Company policy governs other sources; install verifies first |
| 12 | Low | No CI upgrade path | CI required check if runners exist |

Kept unchanged per reviewer: export-control rule, capability rule, "instructions are code", yes/no checklist, pre-registration and saved-prompt baseline, paired coin-flip runs and 7-of-8 sign test, pulse privacy design, "never penalised", step 0 stop, ADR-001 exit plan.
