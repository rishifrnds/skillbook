# REQ-F12 plan — v1 (after round 1; supersedes v0 where they differ)

- Refactor (behaviour-neutral for lint): extract `split_frontmatter(text) -> (lines_between, end_index) | error` from `check_frontmatter`; F05 tests must still pass unchanged (regression gate).
- `load_cfg(root)`: strict parse of `skillbook.cfg`; only `repo_url`.
- `valid_repo_url(u)`: strip one trailing `/`, full-match regex; reject `@` (userinfo) implicitly via the character class.
- `collect(root)`: per skill dict with normalised enum values; owner and description kept as written (stripped).
- `refusals(skills)`: F010 regex `://|www\.|@|#[0-9]` on description and owner → list of (skill, field).
- `md_escape(s)`: collapse whitespace; backslash before each of ``\ ` * _ [ ] < > | ~ &``.
- `render_catalog(skills, tokens, repo)`: sections per domain with GitHub-style anchors (`#domain` lower-case, already `[a-z-]`).
- `write_catalog(root, text)`: link refusal, `tempfile.mkstemp(dir=root, prefix="CATALOG.md.", suffix=".tmp")` (O_EXCL), write bytes, `os.replace`, `finally` unlink if present; PermissionError → message, exit 1.
- `.gitattributes`: add `CATALOG.md text eol=lf`.
- `.github/ISSUE_TEMPLATE/skill-feedback.md` and `skillbook.cfg` (no repo_url yet: the company repo address is unknown — **Confirm**).
- Tests: `tests/test_catalog.py` per spec acceptance; F05 suite rerun as regression.
- Budget: ~150 lines implementation, ~350 lines tests.
