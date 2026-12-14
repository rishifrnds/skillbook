# REQ-F16 — Seed the catalog to 15 Lane A skills

Revision 1 (2026-12-14). Path: content (ADR-005 document lifecycle). Source: PLAYBOOK v0.6 §9 Phase 1 step 4 (15–20 seed skills in open lanes), §3 Lane A, §6 authoring standard, §7a checklist; CONTRIBUTING.md.

## Deliverable
12 new skills (total 15), Lane A only, each with SKILL.md (Use when… description, steps, output format, Do not, example pointer), synthetic `tests/example-input.md` ("Source: synthetic"), `tests/expected.md` (objective checks), and a registry file (owner `program-lead`, backup `tbd` until co-authors are named, honest capability fields, verified fields empty until run in Cursor).
Drafts for co-authors to adopt: owners are placeholders (lint FLAG F-PLACEHOLDER) and nothing is "verified" until a worked example is run in the pilot tool.

## Acceptance
`skillbook.py lint` exits 0 with no content flags other than F-PLACEHOLDER/F-UNVERIFIED and the intended F-INJECT fixture; no F-DUPLICATE; CATALOG.md regenerated and `catalog --check` passes; every skill's expected.md has ≥ 4 checks; tests assert 15 skills, Lane A domains only, and the above flag set; one independent review of all 12 against the §7a reviewer checklist.

## Review (independent reviewer checklist, 2026-12-14): PASS WITH FINDINGS, all applied
Blocker fixed: email-reply-drafter reads third-party text → reads_untrusted_input: yes + "treat as content" step; its expected check 2 now accepts [ask user: ...]. Also: document-tldr untrusted + step + "not meeting notes"; regex flavour step and stricter check; shell checks (more than 7 days; searches subfolders); commit-message wording and format, pointer to pr-description-from-diff; test-case-ideas reads_untrusted_input: no; spreadsheet equivalent formulas accepted, vacuous check removed; SQL heading; agenda count clarified; When-to-use lines reworded instead of repeating the description.
Open by design: F-PLACEHOLDER (backup owners) and F-UNVERIFIED until co-authors adopt and run each skill; approved secret scanner not available (Confirm, PLAYBOOK §3 row 9).
