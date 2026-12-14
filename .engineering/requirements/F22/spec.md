# REQ-F22 — Phase 2 sign-off package (draft)

Revision 1 (2026-12-14). Path: document lifecycle (ADR-005). Source: PLAYBOOK v0.6 §9 Phase 2 (package contents: measured token and human-turn results, adoption counts labelled self-reported, architecture, threat model — instructions as code, capability rule, incidents — data rules and the request to open product-flow skills, export-control proposal by IdP group, privacy screening or DPIA for telemetry, hosting, use-existing-vs-build choice, support model, exit plan), §3, §5, §7, ADR-001/003/004; the delivered tools (lint, catalog, CI, measure, stopgo) and documents.

## Deliverable: docs/SIGNOFF_PACKAGE.md
Every section of PLAYBOOK §9 Phase 2 present; facts limited to what the repo shows; pilot results as explicit `[fill from pilot: …]` slots naming the command that produces them (`skillbook.py measure`, `skillbook.py stopgo`); open Synopsys questions as **Confirm** with CURSOR_QUESTIONS ids; owner = sponsor, prepared by the program lead; no invented Synopsys facts.

## Acceptance
tests/test_templates.py TestSignoffPackage: one heading per Phase 2 item (parsed from PLAYBOOK §9 Phase 2 list is impractical; fixed list of 11 headings asserted); results slots reference `measure` and `stopgo`; "self-reported" label on adoption; exit plan mentions plain SKILL.md in Git; no unresolved "TODO"; ≤ 120 lines. One independent review.

## Review (independent, compliance auditor, 2026-12-14): FAIL → all findings applied
Overclaims fixed: repo is public (not restricted); a PR can edit gate.yml and tests, branch protection not set, PR path untested; hidden-text table is Python's unicodedata 15.0.0, hand-listed extras unchecked, no homoglyphs; controls table gains a Status column (scanner not in place, no waiver). Added Known limits, governance items (write rights, access review, audit trail, retention, IP, works council), pulse form no longer called anonymous, decision table with approvers/preconditions/options, as-of commit. Tests assert the overclaims stay out.
