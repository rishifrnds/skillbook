# REQ-F19 — Anonymous weekly pulse form (text, notice, retention, hand-off)

Revision 1 (2026-12-14). Path: document lifecycle (ADR-005). Source: PLAYBOOK v0.6 §9 Phase 1 step 8 (anonymous, no sign-in capture, two closed questions + optional free text with notice, team totals only with ≥5 responses, no per-person figures, delete raw responses at end of Phase 2, privacy contact approves first, countries with unresolved consultation excluded), §3 row 8; F21 spec rev 3 amendment 7 (PULSE.csv header is the F19→F21 contract, typed by hand, never committed).
Out of scope: creating the form in a real tool (needs an approved form tool and the privacy contact's approval — **Confirm**).

## Deliverable: docs/PULSE.md
- Exact question text: "Did you use a skill from the pilot this week? (yes / no)" and "Roughly how many minutes did skills save you this week? (0, 1–15, 16–60, more than 60)" plus optional free text "Anything to improve?" with the notice "Do not include names, customer or project information."
- Form settings: no sign-in capture, no name or email fields, no IP or device collection where the tool allows, one response per person per week by honour.
- Privacy notice text shown on the form (what is collected, who sees it, how long it is kept, that it is anonymous and voluntary).
- Weekly routine for the form owner: count invitees (sent), responses, "yes" answers; type one row into PULSE.csv (`week,sent,responses,used_yes`) kept outside the repo; never share per-person answers; free text read by the form owner only, never quoted with identifying details.
- Retention: delete raw responses at the end of Phase 2; PULSE.csv totals kept with the stop/go record.
- Before launch checklist: privacy contact approved form, notice and retention; works-council or employee-representative question answered per country; members in unresolved countries not sent the form.
- Minutes saved is never used for go/no-go (self-reports overstate savings).

## Acceptance
tests/test_templates.py TestPulseDoc: required question and notice strings present verbatim; the PULSE.csv header in the doc equals the header `stopgo` requires (read from scripts/skillbook.py); "never committed", "fewer than 5", "delete raw responses", "privacy contact" present; ≤ 80 lines. One independent review.

## Review (privacy, independent, 2026-12-14): PASS WITH FINDINGS, all applied
1–2. Notice rewritten: no over-promised anonymity, purpose, never used to assess individuals, deletion date placeholder, contacts. 3. Calendar-date retention; delete personal free text on reading; never export raw responses. 4. Minutes question: band counts reported only for weeks with ≥5 responses (not in PULSE.csv, never gating). 5. Form owner separation. 6. Excluded members not in `sent`; small-group warning. 7. DPIA screening / lawful basis / record of processing (Confirm); unanimous-week residual accepted by privacy contact.
