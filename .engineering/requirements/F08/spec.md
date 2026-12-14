# REQ-F08 — PR reviewer checklist and CODEOWNERS

Revision 1 (2026-12-14). Path: document/template lifecycle (ADR-005). Source: PLAYBOOK v0.6 §7a items 3–6, §4 (scripts reviewed by the security contact), F05 spec rev 5 amendment 3 (gate of record runs from origin/main; scripts/, tests/, tooling/ are CODEOWNER paths).

## Deliverables
1. `.github/pull_request_template.md`: author checks (lint exit 0, catalog --check exit 0, worked example verified and `verified_*` filled), the full §7a.3 reviewer checklist as checkboxes with "any no or unsure blocks the merge", the §7a.5 rule that the reviewer runs lint from origin/main against the PR head and pastes the output, a line that every lint FLAG is explained or fixed, and a place for the pasted output.
2. `.github/CODEOWNERS`: default owners for everything; explicit owners for `/scripts/`, `/tests/`, `/tooling/` and `/skills/*/scripts/`; comments saying to replace handles with the pilot co-authors and the security contact (**Confirm** handles).

## Acceptance (tests/test_templates.py)
- Every bullet of PLAYBOOK §7a.3 "Reviewer checklist" maps to a checkbox in the PR template; the test parses the PLAYBOOK bullets, so a new PLAYBOOK bullet without a template line fails the test.
- Author checks and the origin/main reviewer-run rule are present.
- CODEOWNERS has a default rule and the four protected paths, each with at least one `@` owner, and the last matching rule for `skills/x/scripts/y` is the scripts rule (GitHub uses the last match).
- One independent review of both files against PLAYBOOK §7a.
