# REQ-F17 — CONTRIBUTING.md (one-page author guide)

Revision 1 (2026-12-14). Path: document lifecycle (ADR-005). Sources: PLAYBOOK v0.6 §3 (lanes, export control), §6 (authoring standard), §7a (gate, instructions are code, capability rule), §7c (incidents); lint F05 + CR1 (E-CATALOGTEXT); catalog F12; reuse per docs/REUSE.md (semiskill AUTHORING_CONTRACT §2 verb honesty / coverage / human verification ideas; skillshare DATA_CLASSIFICATION prohibited content and fixture checklist), adapted and de-domained.
Out of scope: the recorded 45-minute authoring session (needs a person; stays open under F17 on the dashboard as "recording").

## Acceptance (tests/test_templates.py TestContributing)
- Sections: what a skill is; what you may write about (Lane A, Lane B on approval, closed list, export rule); never include (prohibited content); write it (the 8 PLAYBOOK §6 rules); check it (lint, catalog, commands); capability fields and the capability rule; open a pull request; after merge (feedback issues, updates, incidents).
- Every PLAYBOOK §6 numbered rule is represented (test parses §6).
- The literal commands `python scripts/skillbook.py lint`, `lint --skill`, `catalog`, `catalog --check` appear.
- At most 130 lines (one page in a rendered view).
- One independent review.

## Review (independent, 2026-12-14): PASS WITH FINDINGS, all applied
1. Where templates are copied and naming rule. 2. `reads_untrusted_input` named in the capability rule; `domain` in rule 8. 3. "Do not publish directly from Cursor's UI"; install points to INSTALL.md (F13). 4. Full §4 script conditions incl. security contact + co-author. 5. Exact lint behaviour (refused vs flagged phrases, 300 characters). 6. Reviewer detail cut; frontmatter glossed. 7. Prerequisites; Lane B status and domain.
Note: `INSTALL.md` is referenced and is delivered by F13 (next in the triage order).
