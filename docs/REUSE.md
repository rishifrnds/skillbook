# Reuse from earlier projects (14 Dec 2026)

Surveyed read-only: `D:\code\VLSI\semiskill` (Python DV-skill governance platform, WIP pilot) and `D:\code\VLSI\skillshare` (TypeScript local mock "AI Skills Hub").

| Need | Reused | How |
|---|---|---|
| lint: risky-pattern rules | semiskill `authoring/lint_body.py`, `authoring/verify_skill.py` | **Rules re-implemented**, not copied: URL, curl/wget, base64 ≥200, dynamic exec, secret shapes (private key, AKIA, ghp_/github_pat_, xox, JWT, credential assignment), internal URL, private IP, injection phrases ("ignore previous", "disregard", "you are now", "forget everything", "override your", "do not tell the user", "without asking"), strong-secret paths (`.ssh`, `id_rsa`, `.aws`, `.env`, `credentials`), shell invocation (`curl … | sh`, `rm -rf /`). Note semiskill's documented bug: a leading `\b` before `.ssh`/`.env` never matches — avoided. |
| lint: frontmatter rules | semiskill `authoring/lint.py` | Rules re-implemented: name regex, ≤64, equals folder; "Use when" in description. Its allowed-tools set is not read-only, so not reused. |
| lint: hidden characters | skillshare `command-centre/queue.mjs` | Idea only (covered ESC/CSI and bidi); our range is wider. |
| lint: tests | semiskill `tests/authoring/test_lint_body.py`; skillshare secret-marker trick | Ideas: stdlib-only assertion; build secret-shaped test strings by concatenation so test files hold no secret-shaped literals. |
| catalog | semiskill `ui-local/config/links.ts` | Idea: per-skill feedback URL template with `{name}`; https-only. |
| CONTRIBUTING / PR checklist | semiskill `docs/AUTHORING_CONTRACT.md` §2–3; skillshare `DATA_CLASSIFICATION.md`, `THREAT_MODEL.md` TM-04..08, `TEST_STRATEGY.md` T-03/10/11 | Text to adapt later (REQ order 3). |
| token measurement, Cursor packaging | — | Nothing reusable; new work. |
| seed skills | — | None: semiskill's 84 skills are EDA-specific and marked internal-use; third-party `.agents` skills are not ours. |

**Not copied:** any semiskill DV skill or `skills/_shared`, `docs/snps/*`, files naming the company, third-party skills, settings, `.env` files. No code was copied verbatim: the earlier skillshare reuse assessment notes semiskill's licensing status is unresolved.
