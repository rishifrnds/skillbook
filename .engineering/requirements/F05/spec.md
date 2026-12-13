# REQ-F05 — `skillbook.py lint`: the pilot skill gate (incl. F06 token/duplicate checks)

Spec revision: 3 (2026-12-14; after plan-review round 1). Source of truth: `docs/PLAYBOOK.md` v0.6 §5, §6, §7a; reuse per `docs/REUSE.md`. Risk tier: **medium-high** (safety gate; a silent pass lets unsafe content reach colleagues). Verification profiles: A (deterministic software) + adversarial inputs.

## Interface
`python scripts/skillbook.py lint [ROOT] [--json]`
- ROOT defaults to the repo root (the folder holding `skills/` and `registry/`).
- Text output: `LEVEL CODE path:line: message`, LEVEL ∈ {ERROR, FLAG, INFO}; line is 0 when not applicable. Last line: `summary: E errors, F flags, N skills`.
- `--json`: `{"version": 1, "findings": [{level, code, path, line, message}], "summary": {errors, flags, skills, description_tokens_total}}`, `sort_keys=True`, `ensure_ascii=True`.
- Ordering: findings sorted by (path, line, code, message). Output written as UTF-8 with `\n` through `sys.stdout.buffer`; same input ⇒ byte-identical output on Windows and POSIX.
- Messages never echo matched text (output is pasted into PRs): only code, path, line and a fixed description. Paths are printed only if they pass the filename rule; otherwise as `<invalid name #k>`.
- Exit code: 0 if no ERROR; 1 if any ERROR or any uncaught exception (fail closed); 2 on usage error (ROOT missing or has no `skills/`).
- Stdlib only (Python ≥3.9). Read-only: never writes, never runs skill content, no network.

## Frontmatter: strict subset, fail closed
After replacing `\r\n` with `\n`, split on `\n` only (never `str.splitlines`). The file must start with `---\n`; the frontmatter ends at the next line that is exactly `---`. Every line between must match `^[a-z][a-z-]*:( .*)?$` at column 0. Anything else is `E-FRONTMATTER`: indented, `- ` item, comment, blank or tab-led lines; values starting with `>` `|` `&` `*` `!` `[` `{` `%` `@` `` ` ``; unquoted values containing `: ` or ` #`; any backslash inside a double-quoted value; unbalanced quotes; duplicate keys. Allowed keys: `name`, `description`, `allowed-tools`, `license`; any other key is `E-FRONTMATTER`. Matching outer quotes are removed from the value.

## Registry: same strict parser, plus `#` comment lines and blank lines allowed.

## Sub-requirements

| ID | Behaviour | Level / code |
|---|---|---|
| F001 | Every entry in `skills/` is a directory containing a file named exactly `SKILL.md` (by `listdir` name, not `exists()`) | ERROR `E-NOSKILL`; non-directory entry in `skills/` → `E-LAYOUT` |
| F002 | Frontmatter present and valid per the strict subset | ERROR `E-FRONTMATTER` |
| F003 | `name` present, matches `^[a-z0-9]+(-[a-z0-9]+)*$`, ≤64 chars, equals folder name | ERROR `E-NAME` |
| F004 | `description` present, ≤300 chars, ≤2 sentences (sentence = `[.!?]` followed by whitespace or end), contains "use when" (case-insensitive) | ERROR `E-DESC` |
| F005 | Description contains a broad phrase: `any task`, `all tasks`, `every task`, `anything`, `everything`, `always use` | ERROR `E-BROAD` |
| F005b | Description contains bare `always` or `every` (word, case-insensitive) | FLAG `F-BROAD` |
| F006 | `allowed-tools`, if present: comma- or space-separated, exact case, no parentheses, each in {Read, Grep, Glob, LS} | ERROR `E-TOOLS` |
| F007 | Exactly one `registry/<name>.yaml` per skill; no registry file without a skill; no non-`.yaml` entry in `registry/` | ERROR `E-REGISTRY` |
| F008 | Registry keys: `owner`, `backup_owner`, `domain`, `reads_untrusted_input` (yes/no), `touches_private_data` (none/internal), `outbound` (none/files/network/mcp), `executes` (no/scripts/shell); values lower-cased before checking; `domain` ∈ {writing, code-review, scripting, data-analysis, it-and-admin, public-engineering}; `customer` not allowed | ERROR `E-REGFIELD` |
| F008b | Optional keys `verified_tool`, `verified_model`, `verified_date`; any other key | FLAG `F-REGEXTRA` |
| F008c | `owner` or `backup_owner` equal to `tbd`, `todo`, `?`, empty, or the same person | FLAG `F-PLACEHOLDER` |
| F008d | Any `verified_*` empty | FLAG `F-UNVERIFIED` |
| F009 | `reads_untrusted_input: yes` ⇒ `outbound: none` and `executes: no`; a `scripts/` folder with `executes: no` | ERROR `E-CAPABILITY` |
| F010 | Hidden characters in any file of the skill folder or its registry file: all Cc except TAB and LF (CR allowed only as part of CRLF); U+0080–U+009F (incl. CSI U+009B); all Cf (incl. U+00AD, U+061C, U+180E, U+200B–U+200F, U+202A–U+202E, U+2060–U+2064, U+2066–U+206F, U+FEFF anywhere incl. leading BOM, U+FFF9–U+FFFB, U+E0001, U+E0020–U+E007F); U+2028, U+2029; U+034F; U+115F, U+1160, U+3164, U+FFA0; variation selectors U+FE00–U+FE0F and U+E0100–U+E01EF. Ranges are hard-coded (not from `unicodedata`). Message names the code point. | ERROR `E-HIDDEN` |
| F011 | Non-ASCII characters in `name` or `description` | ERROR `E-NONASCII` |
| F012 | File not valid UTF-8, or larger than 256 KB | ERROR `E-BINARY` |
| F012b | A file or directory name (anywhere under the skill folder or in `registry/`) not matching `^[A-Za-z0-9._-]+$`; two names in one folder differing only by case | ERROR `E-FILENAME` |
| F012c | Symlink or Windows reparse point (junction): the skill directory, any descendant, or a registry file. Detected via `lstat`: `S_ISLNK` or `st_file_attributes & FILE_ATTRIBUTE_REPARSE_POINT`. Never followed. | ERROR `E-SYMLINK` |
| F013 | Pattern flags (non-blocking), run on the raw text **and** on a normalised copy (NFKC, casefold, whitespace runs → one space). One finding per (code, file), message gives count, line = first match: `F-URL` `https?://`; `F-NET` `curl `, `wget `, `Invoke-WebRequest`, `fetch(`, `requests.<x>(`, `import requests|urllib|socket`, `socket.`; `F-INSTALL` `pip install`, `npm install`, `conda install`, `git clone`; `F-BLOB` base64 or hex run ≥200; `F-EXEC` `eval(`, `exec(`, `os.system`, `subprocess.`, `curl … | sh`, `rm -rf /`; `F-SECRETPATH` `.ssh`, `id_rsa`, `id_ed25519`, `.aws`, `.env`, `.netrc`; `F-INJECT` ignore/disregard previous/prior/above instructions, you are now a/an/in, forget everything, override your, do not tell the user, without asking/informing/notifying the user; `F-INTERNAL` private IPv4 ranges and `*.internal/.corp/.local/.intranet` hosts; `F-HTMLCOMMENT` `<!--`; `F-ESCAPED` `&#x?[0-9a-f]+;`, `\uXXXX`, `\x1b`, `\033`, `\e[`; `F-CREDASSIGN` JWT shape, `api_key|secret|token|password = <16+ chars>` | FLAG |
| F013b | High-precision secret shapes: private-key header, `AKIA[0-9A-Z]{16}`, `gh[pousr]_[A-Za-z0-9]{36,}`, `github_pat_…`, `xox[baprs]-…` | ERROR `E-SECRET` |
| F014 | `tests/example-input*` and `tests/expected.md` exist | ERROR `E-TESTS` |
| F015 (F06) | Estimated description tokens per skill = ceil(chars/4); total in summary | INFO `I-TOKENS` |
| F016 (F06) | Near-duplicate descriptions: word-set Jaccard ≥0.6 (lower-cased words ≥3 letters) | FLAG `F-DUPLICATE` |
| F017 | Determinism per Interface | — |

Known limits (documented, not checked): Cyrillic/Greek homoglyphs, split or paraphrased instructions, Git mode-120000 symlinks on a checkout with `core.symlinks=false` (the gate of record runs on POSIX or CI). Scanners can be bypassed; the reviewer checklist decides (PLAYBOOK §7a).

## Decision recorded
PLAYBOOK §6.2 says broad words fail lint; §7a.1 lists broad descriptions under flags. Resolution: broad *phrases* are errors, bare `always`/`every` are flags (F005/F005b).

## Negative / boundary / misuse tests (minimum)
Empty `skills/`; folder without SKILL.md; `skill.md` lower-case; SKILL.md empty; frontmatter never closed; each forbidden frontmatter form in the strict-subset list; unknown key; description 300 vs 301 chars; name 64 vs 65; 2 vs 3 sentences; CRLF file (passes); lone CR (E-HIDDEN); leading BOM (E-HIDDEN); each hidden class in SKILL.md body, frontmatter, `references/`, registry; non-UTF-8 file; 256 KB vs 256 KB+1; symlink (POSIX test; Windows junction test when running on Windows); bad filename; case-colliding names; ROOT without `skills/` (exit 2); registry odd case `Yes` (accepted), `customer` (error), extra key (flag), stray non-yaml file (error); secret-shaped strings built by concatenation in tests.

## Acceptance
- Every code has a triggering test and a test where it is absent.
- Sample skills: exit 0 and exactly this pinned finding set: F-INJECT on `skills/pr-description-from-diff/tests/example-input.md` (the intended injection fixture), F-PLACEHOLDER and F-UNVERIFIED on each of the three registry files, and three I-TOKENS lines. Any other finding fails acceptance.
- Property tests (fixed seeds) catch every hidden-character class at random positions in random files; clean random text yields no E-HIDDEN.
- Independent oracle: a literal table in the test file (Default_Ignorable_Code_Point ranges + Cc + the listed Lo fillers and variation selectors, transcribed from the Unicode data, not computed with `unicodedata`) must equal the implementation's set over U+0000–U+10FFFF minus surrogates, after removing TAB, LF, CR.
- Mutation qualification: for each check, the test suite fails when that check's entry is removed from the code table via monkeypatching from the test (no off-switch in the tool).
