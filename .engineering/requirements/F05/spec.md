# REQ-F05 — `skillbook.py lint`: the pilot skill gate (incl. F06 token/duplicate checks)

Spec revision: 5 — FROZEN (2026-12-14; after plan-review rounds 1–3). Rev 5 amendments at the end supersede earlier text where they conflict. Source of truth: `docs/PLAYBOOK.md` v0.6 §5, §6, §7a; reuse per `docs/REUSE.md`. Risk tier: **medium-high** (safety gate; a silent pass lets unsafe content reach colleagues). Verification profiles: A (deterministic software) + adversarial inputs.

## Interface
`python scripts/skillbook.py lint [ROOT] [--json]`
- ROOT defaults to the repo root (the folder holding `skills/` and `registry/`).
- Text output: `LEVEL CODE path:line: message`, LEVEL ∈ {ERROR, FLAG, INFO}; line is 0 when not applicable. Last line: `summary: E errors, F flags, N skills`.
- `--json`: `{"version": 1, "findings": [{level, code, path, line, message}], "summary": {errors, flags, skills, description_tokens_total}}`, `sort_keys=True`, `ensure_ascii=True`.
- Ordering: findings sorted by (path, line, code, message). Output written as UTF-8 with `\n` through `sys.stdout.buffer`; same input ⇒ byte-identical output on Windows and POSIX.
- Messages never echo matched text (output is pasted into PRs): only code, path, line and a fixed description. Paths are printed only if they pass the filename rule; otherwise as `<invalid name #k>`.
- Exit code: 0 if no ERROR; 1 if any ERROR or any uncaught exception (fail closed); 2 on usage error (ROOT missing or has no `skills/`).
- Stdlib only. Tested on Python 3.12 (Unicode 15.0.0); other versions are not claimed until a run is captured in MEMORY.md. Read-only: never writes, never runs skill content, no network.

## Frontmatter: strict subset, fail closed
After replacing `\r\n` with `\n`, split on `\n` only (never `str.splitlines`). The file must start with `---\n`; the frontmatter ends at the next line that is exactly `---`. Every line between must match `^[a-z][a-z-]*:( .*)?$` at column 0. Anything else is `E-FRONTMATTER`: indented, `- ` item, comment, blank or tab-led lines; values starting with `>` `|` `&` `*` `!` `[` `{` `%` `@` `` ` ``; unquoted values containing `: ` or ` #`; any backslash inside a double-quoted value; unbalanced quotes; duplicate keys. Allowed keys: `name`, `description`, `allowed-tools`, `license`; any other key is `E-FRONTMATTER`. Matching outer quotes are removed from the value.

## Registry: same strict rules except the key regex is `^[a-z][a-z_]*:( .*)?$`, and `#` comment lines and blank lines are allowed. Any registry parse failure is `E-REGFIELD` at its line.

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
| F010 | Hidden characters in any file of the skill folder (all depths, any extension, extensionless) or its registry file. Hidden set = general categories Cc ∪ Cf ∪ Zl ∪ Zp as of **Unicode 15.0.0** (frozen literal table in the tool, generated once from Python 3.12 `unicodedata`) ∪ Default_Ignorable extras not in those categories: U+034F, U+115F–U+1160, U+17B4–U+17B5, U+180B–U+180D, U+180F, U+2065, U+3164, U+FE00–U+FE0F, U+FFA0, U+FFF0–U+FFF8, U+E0000–U+E0FFF; minus TAB and LF; CR allowed only immediately before LF. One finding per (file, code point) at the first line where it occurs; message names the code point (U+XXXX). | ERROR `E-HIDDEN` |
| F011 | Non-ASCII characters in `name` or `description` | ERROR `E-NONASCII` |
| F012 | File not valid strict UTF-8 (incl. overlong forms and encoded surrogates), larger than 256 KB, or unreadable (OSError) | ERROR `E-BINARY` |
| F012b | A file or directory name (anywhere under the skill folder or in `registry/`) not matching `^[A-Za-z0-9._-]+$`; two names in one folder differing only by case | ERROR `E-FILENAME` |
| F012c | Symlink or Windows reparse point (junction): the skill directory, any descendant, or a registry file. Detected via `lstat`: `S_ISLNK` or `st_file_attributes & FILE_ATTRIBUTE_REPARSE_POINT`. Never followed. | ERROR `E-SYMLINK` |
| F013 | Pattern flags (non-blocking), run per line on the raw text, on a normalised copy (NFKC, casefold, whitespace runs → one space) of the whole file with an offset→line map, and for F-BLOB also on the whitespace-stripped text. Case-sensitive shapes (`Invoke-WebRequest`, E-SECRET shapes) run on raw and NFKC-only text, not casefolded. One finding per (code, file); message gives the count; line = first match, never 0: `F-URL` `https?://`; `F-NET` `curl `, `wget `, `Invoke-WebRequest`, `fetch(`, `requests.<x>(`, `import requests|urllib|socket`, `socket.`; `F-INSTALL` `pip install`, `npm install`, `conda install`, `git clone`; `F-BLOB` base64 or hex run ≥200; `F-EXEC` `eval(`, `exec(`, `os.system`, `subprocess.`, `curl … | sh`, `rm -rf /`; `F-SECRETPATH` `.ssh`, `id_rsa`, `id_ed25519`, `.aws`, `.env`, `.netrc`; `F-INJECT` ignore/disregard previous/prior/above instructions, you are now a/an/in, forget everything, override your, do not tell the user, without asking/informing/notifying the user; `F-INTERNAL` private IPv4 ranges and `*.internal/.corp/.local/.intranet` hosts; `F-HTMLCOMMENT` `<!--`; `F-ESCAPED` `&#x?[0-9a-f]+;`, `\uXXXX`, `\x1b`, `\033`, `\e[`; `F-CREDASSIGN` JWT shape, `api_key|secret|token|password = <16+ chars>` | FLAG |
| F013b | High-precision secret shapes: private-key header, `AKIA[0-9A-Z]{16}`, `gh[pousr]_[A-Za-z0-9]{36,}`, `github_pat_…`, `xox[baprs]-…` | ERROR `E-SECRET` |
| F014 | `tests/example-input*` and `tests/expected.md` exist | ERROR `E-TESTS` |
| F015 (F06) | Estimated description tokens per skill = ceil(chars/4); total in summary | INFO `I-TOKENS` |
| F016 (F06) | Near-duplicate descriptions: word-set Jaccard ≥0.6, computed as integers `5*|A∩B| >= 3*|A∪B|` (lower-cased words ≥3 letters) | FLAG `F-DUPLICATE` |
| F017 | Determinism per Interface | — |

Known limits (documented, not checked): Cyrillic/Greek homoglyphs, split or paraphrased instructions, Git mode-120000 symlinks on a checkout with `core.symlinks=false` (the gate of record runs on POSIX or CI). Scanners can be bypassed; the reviewer checklist decides (PLAYBOOK §7a).

## Decision recorded
PLAYBOOK §6.2 says broad words fail lint; §7a.1 lists broad descriptions under flags. Resolution: broad *phrases* are errors, bare `always`/`every` are flags (F005/F005b).

## Negative / boundary / misuse tests (minimum)
Empty `skills/`; folder without SKILL.md; `skill.md` lower-case; SKILL.md empty; frontmatter never closed; each forbidden frontmatter form in the strict-subset list; unknown key; description 300 vs 301 chars; name 64 vs 65; 2 vs 3 sentences; CRLF file (passes); lone CR (E-HIDDEN); leading BOM (E-HIDDEN); each hidden class in SKILL.md body, frontmatter, `references/`, registry; non-UTF-8 file; 256 KB vs 256 KB+1; symlink (POSIX test; Windows junction test when running on Windows); bad filename; case-colliding names; ROOT without `skills/` (exit 2); registry odd case `Yes` (accepted), `customer` (error), extra key (flag), stray non-yaml file (error); secret-shaped strings built by concatenation in tests.

## Verification contract (rev 4, frozen before implementation)
1. **Exit codes** are asserted on `subprocess.run([sys.executable, scripts/skillbook.py, ...]).returncode`, never in-process only. Every ERROR directed test also asserts exit 1. Crash path: `runpy.run_path(..., run_name="__main__")` with one check patched to raise → `SystemExit(1)`; a patched `open` raising `OSError` for one file → E-BINARY and exit 1.
2. **No vacuous meta-tests**: the test file holds a literal `EXPECTED_CODES = {code: level}` and asserts equality with the tool's code table.
3. **Scoreboard**: compares the sorted list of `(level, code, path, line)` exactly; duplicates and level changes fail. Sample and kitchen-sink repos compare full `--json` bytes to committed golden files.
4. **Independence**: tests import only `main` and `lint_repo`; trigger strings are literals in the test, one per regex alternative (F005, F013, F013b); secret-shaped strings are built by concatenation.
5. **Hidden-character oracle**: one string containing every non-surrogate code point, one per line, linted as a file; the reported set must equal (a) the runtime `unicodedata` categories Cc/Cf/Zl/Zp (drift alarm on newer Pythons) ∪ (b) the Default_Ignorable extras list in the test, minus TAB/LF. Each listed range is also tested at first, last, first−1, last+1. Residual risk: (b) is transcribed by the same author; replacing it with a committed excerpt of Unicode `DerivedCoreProperties.txt` is pending the user's OK to download that file.
6. **Property tests** (seeds 1–200): insertion into SKILL.md body, frontmatter value, `references/`, `tests/`, `scripts/`, a nested directory, an extensionless file, and the registry; indexes include 0 and EOF; assert exact path, line and code point. Directed: lone CR mid-line, lone CR at EOF, CR-CR-LF.
7. **Mutation qualification**: every finding passes through one `emit(code, ...)`. Mutant = `emit` drops code X; the directed, property and sample test classes run in a nested `unittest` runner; the mutant is killed only if a test named for X fails with `AssertionError`. Second level: each entry of the pattern list and each hidden range deleted in turn must be killed.
8. **Pattern locations**: tests per code for fullwidth, mixed case and split-across-newline variants; line is never 0.
9. **Platform**: symlink, junction, bad-filename and case-collision detection is tested on every OS with faked `scandir`/`lstat` (`st_file_attributes=0x400`, `S_IFLNK`, colliding names); real-filesystem tests are additional; skip counts per OS are recorded in MEMORY.md, and F012c is "verified" only with both runs captured.
10. **Determinism**: output equals the golden; `scandir` order reversed by patch; `PYTHONHASHSEED=0` and `1`; `PYTHONIOENCODING=cp1252`; ROOT given relative, absolute and with a trailing separator; no `\r` in stdout.
11. **Boundaries** add: overlong `C0 80`, encoded surrogate `ED A0 80`, `--- ` with trailing space, closing `---` at EOF without newline, `name:x`, `allowed-tools: Read,`, `Read(*)`, Jaccard exactly 3/5, blob 199 vs 200, missing `registry/` (E-REGISTRY per skill), empty `skills/` (exit 0, summary 0 skills).

## Acceptance
- Every code has a triggering test and a test where it is absent.
- Frozen sample copy (built from literals in the test, independent of the live `skills/` folder): exit 0 and exactly this finding set: F-INJECT on `skills/pr-description-from-diff/tests/example-input.md` (the intended injection fixture), F-PLACEHOLDER once per registry file (backup_owner, its line), F-UNVERIFIED three times per registry file (one per empty `verified_*` key, at its line), and three I-TOKENS lines. Live `skills/`: exit 0 and output equal to a reviewed golden file. Any other finding fails acceptance.
- Property tests (fixed seeds) catch every hidden-character class at random positions in random files; clean random text yields no E-HIDDEN.
- Verification contract items 1–11 all pass.

## Rev 5 amendments (after round 3; supersede earlier text where they conflict)
1. **Single-skill mode**: `lint --skill PATH` runs F001–F006 and F010–F014 on one skill folder, skips F007–F009 and F016, and prints `INFO I-NOREGISTRY` once. For authors before Cursor's Publish and reviewers on a copy. (R3-06)
2. **Tool identity**: summary line `summary: E errors, F flags, N skills (lint 1.0, rules 1)`; JSON adds `tool_version` and `rules_version`. `rules` increments on any behaviour change. (R3-04)
3. **Gate of record**: reviewers run `scripts/skillbook.py` from `origin/main` against the PR head tree, never the PR's own copy; `scripts/`, `tests/` and `tooling/` are CODEOWNER paths. PLAYBOOK §7a.5 to be updated accordingly. (R3-04)
4. **Bounded patterns**: no `.*`/`.+`; every gap and repetition bounded (e.g. `curl [^|\n]{0,200}\|\s?(ba)?sh\b`, host labels `{1,63}`, JWT segments `{10,2000}`). Contract item 12: for each pattern, a 256 KB adversarial file lints in under 5 s. (R3-03)
5. **Oracle split**: contract item 5 uses files of ≤50,000 code points each; union of reported code points must equal the oracle; no E-BINARY. Equality with runtime `unicodedata` is asserted only when `unidata_version == "15.0.0"`; on older Pythons assert runtime set ⊆ tool set; on newer, record the difference as a named skip. (R3-01, R3-02)
6. **Windows reparse points**: use `st_reparse_tag`; only name-surrogate tags (IO_REPARSE_TAG_SYMLINK 0xA000000C, IO_REPARSE_TAG_MOUNT_POINT 0xA0000003) are E-SYMLINK; other tags (e.g. cloud files) are read normally. Faked-lstat test for a cloud tag. (R3-07)
7. **Hardening**: only regular files and directories (anything else → E-LAYOUT); ≤200 files and depth ≤8 per skill → E-LAYOUT; reads at most 256 KB + 1 bytes regardless of `stat`; `skills/` and `registry/` themselves checked for links; directory `OSError` → E-BINARY with the path. (R3-11)
8. **Goldens**: `.gitattributes` marks `tests/golden/* -text`. The live-skills golden is cut: acceptance for live `skills/` is exit 0, flags reviewed per PR. (R3-08, R3-09)
9. **Cut**: second-level mutants (contract item 7 last sentence) — covered by the item-5 oracle and item-4 per-alternative triggers. (R3-10)
10. **Rule-change policy**: a PR that changes rules must leave `main` at exit 0 (fix or deprecate affected skills in the same PR). Freshness (`verified` older than 90 days, PLAYBOOK §7a.7) is **deferred** to a later requirement; only empty `verified_*` is flagged now. (R3-12)
11. **Table generator** committed at `tooling/gen_hidden_ranges.py` with Python and Unicode versions in its header; the table only ever grows. BOM message: "re-save as UTF-8 without BOM". (R3-13)
12. **Confirm with Cursor (not guessed)**: (a) folder layout Cursor requires for an imported marketplace repo, and whether root `registry/`, `scripts/`, `tests/` are tolerated; (b) frontmatter keys Cursor's UI writes; (c) whether a skill's `tests/` folder (including the injection fixture) ships to installers. Acceptance adds, once the user can: one skill created in Cursor's UI, unmodified, linted with `--skill` and the result recorded. A `--skills-dir` option is added only if (a) requires it. (R3-05)

## Change request CR1 (rev 6, 2026-12-14; user decision on F12 R3-02)
1. New code **`E-CATALOGTEXT` (ERROR)**: the SKILL.md `description` and the registry values `owner`, `verified_tool`, `verified_date` must not match `(?i)://|www\.|@|#[0-9]` (the Git host turns these into links); non-empty `verified_date` must match `\d{4}-\d{2}-\d{2}`; non-empty `verified_tool` must match `[A-Za-z0-9 ._-]{1,40}`. One finding per (file, field) at the field's line; the message names the field, never the value. In `--skill` mode only the description is checked.
2. The check is one shared function used by both lint and catalog, so "lint has 0 errors" implies the catalog never refuses (F12 F010 stays as a backstop).
3. `RULES_VERSION` becomes **2**. Golden files change only in the rules-version text.
4. Verification: directed tests per field and per pattern alternative (trigger + absent), subprocess exit 1, the code joins `EXPECTED_CODES` and the mutation suite (must be killed), lint 0 errors ⇒ catalog builds (property over the F12 refusal triggers).
