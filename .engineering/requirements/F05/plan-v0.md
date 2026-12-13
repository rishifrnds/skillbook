# REQ-F05 implementation plan — v0 (initial)

## Gap analysis
Nothing exists in skillbook: lint is **missing**. Reuse per docs/REUSE.md: semiskill's rule regexes and frontmatter rules are re-implemented (not copied); hidden-Unicode scan, capability rule, token estimate and near-duplicate check are new. Test-string trick from skillshare: secret-shaped test inputs built by concatenation.

## Architecture
One file, `scripts/skillbook.py` (stdlib), with sub-commands added later (`catalog` is REQ next). Structure:
- `parse_frontmatter(text) -> (dict, body, errors)` — minimal parser for `key: value` lines between the first two `---` lines; duplicate keys are an error; values stripped of matching quotes. No YAML library (colleagues need zero installs; flat format is enforced by design).
- `parse_registry(text) -> (dict, errors)` — same flat parser, `#` comments allowed.
- `scan_bytes(path) -> findings` — reads raw bytes; UTF-8 decode (error → E-BINARY); size > 256 KB → E-BINARY; leading BOM stripped once; then per-character check against explicit hidden-character ranges + ESC.
- `scan_patterns(text) -> flags` — compiled regex list, one code per pattern family.
- `lint_skill(dir, registry_dir) -> findings`, `lint_repo(root) -> findings` (sorted by path, code), `jaccard` near-duplicate pass, token estimate.
- `main(argv)` — argparse; prints text or `--json`; returns exit code.
Symlinks: `os.walk(followlinks=False)`; any symlink path → E-SYMLINK, not read.

## Alternatives considered
- PyYAML parsing: rejected (dependency; YAML features like anchors are unneeded and widen the attack surface).
- Separate files per check: rejected (one file is easier for reviewers to run and audit).

## Interfaces
CLI per spec. Finding = `(level, code, relpath, message)` with POSIX relpaths for stable output across OSes.

## Verification strategy
- `tests/test_lint.py` (unittest, stdlib). Fixtures built in temp dirs by helper functions (no fixture files to rot).
- Directed: one pass and one fail case per F001–F017.
- Negative/boundary: every item in the spec's negative list.
- Property-based (fixed seeds 1..200): random printable text + one hidden char from each class at random position, in a random file (SKILL.md body, frontmatter, references/x.md, registry) → must yield E-HIDDEN at that file. Also 200 clean random texts → no E-HIDDEN (false-positive check).
- Independent oracle for hidden chars: `unicodedata.category(c) == 'Cf'` or `c == '\x1b'`, compared against the implementation on all code points U+0000–U+10FFFF (excluding surrogates): every char flagged by the implementation must be Cf or ESC; every Cf char not flagged must be on a written allow-list with a reason (e.g. soft hyphen U+00AD).
- Scoreboard: each test builds expected `{(code, path)}` and compares to actual set; extra or missing findings fail.
- Coverage: a bins file maps every finding code to ≥1 test that triggers it and ≥1 that shows it absent; a test asserts every code in the implementation's code table is hit.
- Regression: lint on the 3 sample skills exits 0 with no ERROR.
- Qualification: mutate the implementation (disable each check in turn via a test hook) and confirm at least one test fails per mutation.

## Risks
- Overblocking real skills (e.g. "every" in a legitimate description) → only description is checked for broad words; FLAG not used there because broad descriptions mis-trigger (PLAYBOOK §6.2).
- Windows paths/CRLF → POSIX relpaths, decode then normalise newlines.
- Scanner evasion (homoglyphs, split keywords) → documented limit; reviewer checklist decides.

## Sequence
1. Code table + parsers. 2. Structure checks. 3. Registry/capability. 4. Byte scan. 5. Pattern flags. 6. Tokens/duplicates. 7. CLI/JSON. Tests written before each step's code.

## Budget
~400 lines of code+tests; one session.
