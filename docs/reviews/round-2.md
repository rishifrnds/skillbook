# Review round 2 — security, data/IP/export, privacy, measurement (on v0.4)

Reviewer: independent security-architect agent, 13 Dec 2026. Verdict: NEEDS WORK — prompt-only skills treated as safe; `site_restriction` restricts nothing; privacy and n=3 / 20% measurement would not survive review.

| # | Sev | Problem | Fixed in v0.5 |
|---|---|---|---|
| 1 | High | SKILL.md body is code; "scripts excluded" is false safety; `allowed-tools` pre-approves tools; broad descriptions hijack sessions | §7a "instructions are code" + forbidden list + lint flags |
| 2 | High | No capability model (untrusted input + outbound = exfiltration) | §5 capability fields + combination rule |
| 3 | High | Repo/install integrity on honour system; pre-commit is not a gate; out-of-repo skills shadow | §7a repo settings, reviewer-run checks, pinned install, `--verify`, `--list-foreign` |
| 4 | High | `site_restriction` only hides a catalog line; export control must be about repo visibility | §3 rule: never commit; pilot repo limited to members; field dropped until Phase 3 |
| 5 | High | Data blacklist unenforceable; need allowlist and yes/no checklist; fixtures leak | §3 pilot allowlist, §7a reviewer checklist |
| 6 | High | No incident/revoke path; "zero findings" rewards hiding | §7c incidents; containment metric |
| 7 | High | Pulse form and measurements are named performance data | Anonymous form, ≥5 aggregation, retention, works-council check |
| 8 | High | n=3 and 20% unsupported; order bias, self-grading, skill overhead ignored | Paired randomized runs, sign test 7/8, blind grading, net overhead |
| 9 | Med | Self-reported minutes inflated (METR 2025) | Minutes non-gating; measured sample target |
| 10 | Med | Script review has no criteria; dependency supply chain | §4 script conditions |
| 11 | Med | Stale/orphaned skills unowned until Phase 4 | `last_verified`, 90/120-day rule, 30-day orphan rule from Phase 1 |
| 12 | Low | Scanner may be missing; Unicode check too narrow | Phase 1 needs scanner or waiver; all-bytes check |
