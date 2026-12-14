# Skill-sharing pilot: Phase 2 sign-off package (draft)

**For:** IT, security, legal, trade compliance, privacy. **Owner:** the pilot's sponsor; prepared by the program lead. **As of:** 2026-12-14, repository state at commit `cc28cbb` (main).
**Status:** draft. `[fill from pilot: …]` slots are completed from the pilot's own outputs; **Confirm** items await answers (docs/CURSOR_QUESTIONS.md, PLAYBOOK §3).

## 1. What we ask for
| Decision | Approver | Preconditions | Options |
|---|---|---|---|
| Continue to a wider rollout (PLAYBOOK §9 Phase 3–4) | Sponsor, IT, security | Stop/go GO; branch protection (F15), an approved secret scanner and restricted repo visibility in place | Approve / approve with conditions / stop |
| Open product-flow skills (closed today, PLAYBOOK §3) | Security, legal, trade compliance | Data rules in section 6 agreed; export control in section 7 agreed | Approve with rules / keep closed |
| Hosting choice (section 9) | IT | Options assessed against section 9 requirements | Vendor catalog / internal platform / stay on Git + Cursor |
| Telemetry beyond the pulse form (section 8) | Privacy | Privacy screening or DPIA | Approve / decline |

## 2. Results (measured, not self-reported)
- Tokens and human turns from paired runs: `[fill from pilot: output of python scripts/skillbook.py measure measurements/pairs.csv --prices measurements/prices.csv --overhead measurements/overhead.csv]`. Verdict rule: skill cheaper in at least 7 of 8 paired runs (ties count as not cheaper), checks passed not lower, net weekly saving after the skill's own loading cost. If Cursor does not show a per-request token split, the result is NO TOKEN CLAIM.
- Stop/go: `[fill from pilot: output of python scripts/skillbook.py stopgo …]` (GO / NO-GO / NOT READY).
- Every task started is reported, including those where the skill did not help.

## 3. Adoption (self-reported)
- Weekly use from the pulse form (docs/PULSE.md): no name or email asked; team totals only, for weeks with at least 5 responses: `[fill from pilot: met / not met per week]`.
- Minutes saved are self-reported and were not used for any decision.
- Merged pull requests from members who are not co-authors: `[fill from pilot]`.

## 4. Architecture
- One Git repository, today **public on GitHub.com** with Lane A content only (company host **Confirm** H1). Skills are `skills/<name>/SKILL.md` in the open Agent Skills format; governance fields live in `registry/<name>.yaml` outside the skill (ADR-001).
- Every change is a pull request. CI runs the gate code (lint, `catalog --check`) **from `main`** against the change, plus the test suite on Linux and Windows (F14).
- A pull request can still edit `gate.yml` and the tests. Branch protection on `main` (F15, set 2026-12-14, applies to admins too): changes only by pull request, with `gate` and both `tests` jobs passing on an up-to-date branch; no force pushes or deletion. Required code-owner review on `/.github/`, `/scripts/` and `/tests/` is **not yet set**: with one code owner, no one but the author could approve. CI is verified on pushes to `main` and on a pull request (test PR #1, run 49246756856: gate from `main` 1f75bd6 against the PR commit; tests pass on Linux and Windows).
- Colleagues install from the Cursor team marketplace fed by this repo (ADR-004, proposed; **Confirm** C1). `CATALOG.md` is the "check before you build" page.

## 5. Threat model and controls
| Threat | Control | Status |
|---|---|---|
| Malicious or careless instructions in a skill | Instructions treated as code; lint flags risky patterns; yes/no reviewer checklist (PLAYBOOK §7a) | In place |
| Prompt injection through untrusted input | Capability rule: a skill that reads untrusted input has no outbound access and runs nothing; enforced by lint | In place |
| Secrets or customer data in a skill | Lane A subjects only; lint secret shapes; reviewer checklist | In place |
| Secrets missed by lint | Approved secret scanner (**Confirm** §3 row 9); PLAYBOOK §7a needs a scanner or a written waiver before Phase 1 | Not in place; no waiver yet |
| Hidden text | Lint rejects hidden and control characters against a Unicode 15.0.0 table generated from Python's `unicodedata` | In place (limits below) |
| A pull request weakening the gate | Gate code from `main`; required checks via branch protection (F15); CODEOWNERS | Partial: code-owner review not required until co-authors are named |
| Unreviewed skills published from Cursor's UI | Not used for shared skills (CONTRIBUTING, INSTALL); "Allow Members to Publish" setting (**Confirm** B2) | Proposed |
| A finding reaching colleagues | Incident route: private reporting while public, revoke via repo and Cursor admin, purge (docs/INCIDENTS.md) | Written; not yet exercised |

**Known limits**
- One CODEOWNER, a placeholder handle that also stands in for the security contact; "a reviewer other than the author" cannot be met until co-authors are named.
- Hand-listed invisible characters are not yet checked against Unicode's official data; look-alike (homoglyph) letters are not detected.
- How fast a Cursor removal reaches installed machines is undocumented (**Confirm** D4); Cursor's audit log is Enterprise-only (D5).
- On a public repo, a history purge cannot reach forks or clones that already exist (§3 row 10).
- Scanners can be bypassed; the reviewer checklist decides.

## 6. Data rules and the product-flow request
- Today: Lane A only (general work practice); Lane B (public-standards engineering) on one written answer; product flows, customer, foundry and licensed content closed (PLAYBOOK §3).
- Request: open product-flow skills under `[fill: rules agreed with security and legal — permitted data classes, reviewer pool, examples]`.
- IP ownership of contributed skills (**Confirm** §3 row 7) and works-council consultation (**Confirm** §3 row 8) are open.

## 7. Export control
- Today the pilot repo is **public** and holds Lane A content only. Restricting visibility to named members (PLAYBOOK §3) is not yet in place (**Confirm** H1, §3 row 3).
- Proposal: visibility enforced by IdP groups on the platform chosen in section 9; trade compliance defines which skills need restriction (**Confirm** §3 row 6).

## 8. Privacy
- Pulse form: no name or email asked; team totals only, at least 5 responses; the form tool may record technical details and small groups can be identifiable (docs/PULSE.md). DPIA screening, lawful basis and record of processing by the privacy contact (**Confirm**).
- Measurement files hold only the measurer's own numbers; no prompts or outputs.
- Install or usage telemetry in a wider rollout needs its own privacy screening or DPIA first; aggregate by team, no individual dashboards.

## 9. Hosting and use-existing-vs-build
- Prefer an approved vendor catalog or existing internal platform over a custom build if it meets the gate in PLAYBOOK §7. `[fill: options assessed and recommendation]`.
- Any option must give: plain SKILL.md storage, review before publish, approval tied to the reviewed content, revocation that reaches installed copies, team-level visibility.

## 10. Support model and governance
- Co-authors are maintainers and reviewers; a champion per business unit in Phase 4; fortnightly office hours; the security contact owns scripts and findings. `[fill: named people and hours per week]`.
- Write and merge rights today: the program lead only. Access review: `[fill: cadence, e.g. each phase gate]`.
- Audit trail: Git history and pull-request reviews are the record of every change and approval.
- Retention: `[fill: repository, issues and measurement files — period agreed with IT and privacy]`.

## 11. Exit plan
- Skills stay plain SKILL.md folders in Git (ADR-001). Stopping the program loses nothing: remove the marketplace import, archive the repository; skills remain usable by copying the folders.
