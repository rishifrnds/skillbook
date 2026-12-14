# REQ-F13 — INSTALL.md for the Cursor-based pilot

Revision 1 (2026-12-14). Path: document lifecycle (ADR-005). Sources: PLAYBOOK v0.6 §5 (install matrix: tool | supports Agent Skills? | user path | project path | shows token usage? | verified by and date; only verified tools in scope), ADR-004 (Cursor team marketplace is the install path; reviewed repo; member publishing is not used for shared skills), docs/CURSOR_FEASIBILITY.md and CURSOR_QUESTIONS.md draft answers (B3/B5/D2/D4/E5 unverified), F10 rev 4 (token columns need a per-request split or NO TOKEN CLAIM).
Never invent Cursor UI facts: every unverified step is marked **Confirm** with the question id.

## Deliverable: INSTALL.md
1. Install a shared skill from the Cursor team marketplace (steps as documented by Cursor, marked Confirm until the hands-on test).
2. Update and uninstall (D2, D4 Confirm).
3. Try a skill locally before opening a pull request (copy the folder into Cursor's personal skills location — path **Confirm**), and do not use Publish for shared skills (ADR-004 reviewed mode).
4. Install matrix table with the PLAYBOOK §5 columns; Cursor row filled with what is known and Confirm cells; other tools listed as "not in pilot scope".
5. What `measure` needs from each tool (per-request input/output/cache-read/cache-write) and the NO TOKEN CLAIM fallback.

## Acceptance
tests/test_templates.py TestInstall: the matrix header has exactly the PLAYBOOK §5 columns; the Cursor row exists; every Cursor-specific UI step carries **Confirm**; links to MEASURE.md, CONTRIBUTING.md, CURSOR_QUESTIONS.md; "do not use Publish" rule present; CONTRIBUTING's reference resolves (file exists). One independent review.

## Review (independent, 2026-12-14): PASS WITH FINDINGS, all applied
1. Wrong question ids corrected; new question B7 added to CURSOR_QUESTIONS (skills folders, install menu). 2. Invented example path removed. 3. Token-usage cell no longer overstates E5. 4. ADR-004 marked proposed; Cursor enters scope when the feasibility check passes. 5. Trigger behaviour marked Confirm. 6. What to do if a skill doesn't load; paste the example input; link to CONTRIBUTING Start. 7. Registry field names. 8. Wrong-task cost and Required skills. 9. Measuring section reduced to one line + link.
