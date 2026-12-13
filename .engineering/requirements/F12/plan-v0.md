# REQ-F12 implementation plan — v0

## Gap and reuse
Missing. Reuse inside skillbook.py: `lint_repo` (gate and token total), `parse_strict`, `FM_KEY_RE`/`REG_KEY_RE`, `FILENAME_RE`, `is_link`. From docs/REUSE.md: semiskill `links.ts` idea of a per-skill URL template with an https allowlist.

## Design (in scripts/skillbook.py, ~130 lines)
- `collect(root) -> list[dict]`: for each skill folder (sorted), parse SKILL.md frontmatter and registry with the existing parsers; fields name, description, domain, owner, verified_tool, verified_date, capability fields. Called only after `lint_repo` reports 0 errors, so parse failures cannot occur; any exception → exit 1.
- `md_escape(s)`: backslash-escape the F007 set, replace `&` with `&amp;`, collapse whitespace to single spaces.
- `feedback(name, repo)`: builds the two URLs with `urllib.parse.quote` on the name (names are `[a-z0-9-]` already).
- `render_catalog(skills, tokens, repo) -> str`.
- `write_atomic(path, text)`: refuse if `path` is a link; write `CATALOG.md.tmp` in ROOT with `newline="\n"`, then `os.replace`.
- CLI: `catalog` sub-parser; `--check` compares bytes.

## Verification
`tests/test_catalog.py`: directed per F001–F009; independent table parser (written in the test, unescapes `\X` and `&amp;`, splits on unescaped `|`) as reference model; golden `tests/golden/catalog_sample.md` and `catalog_sample_repo.md`; escaping property test (seeds 1–200, random strings over Markdown specials + letters); `--check` states; atomic write (simulate failure between temp write and replace → old file intact); symlink refusal (fake lstat + real where permitted); lint-error refusal; repo-URL validation table; exit codes via subprocess.

## Risks
Markdown dialect differences between Git hosts (GitHub vs GitLab) → plain escaping that is valid CommonMark; **Confirm** rendering on the company host. Issue template path is GitHub-specific → **Confirm**.

## Budget
~130 lines implementation, ~300 lines tests, 1 issue template.
