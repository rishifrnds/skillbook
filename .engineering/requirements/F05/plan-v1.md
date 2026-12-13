# REQ-F05 implementation plan — v1 (after round 1)

Spec: rev 3. Changes from v0 are driven by findings R1-01..R1-12 (see `review-ledger.md`).

## Gap analysis
Lint is missing. Reuse (docs/REUSE.md): semiskill rule regexes and frontmatter rules re-implemented; skillshare idea for concatenated secret test strings. New: strict frontmatter subset, hidden-character table, capability rule, filename/symlink rules, normalised-text pattern pass, tokens, duplicates.

## Architecture (one file `scripts/skillbook.py`, stdlib)
- **Code table** `CODES = {code: (level, description)}`: the single place each check is declared. Tests read it to assert coverage and monkeypatch it for mutation tests. No runtime switch disables a check.
- `read_text(path) -> (text | None, findings)`: `lstat` first (E-SYMLINK); size cap (E-BINARY); bytes → UTF-8 strict (E-BINARY); no BOM stripping (a BOM is E-HIDDEN via the table).
- `hidden_findings(text, relpath)`: iterate code points with line counting on `\n`; CR allowed only when followed by LF; one finding per (file, code point) with the first line.
- `parse_strict(text, allow_comments) -> (dict, end_line, findings)`: implements the strict subset exactly as spec'd; returns line numbers for messages.
- `pattern_findings(text, relpath)`: each regex runs on the raw text and on `norm = re.sub(r"\s+", " ", unicodedata.normalize("NFKC", text).casefold())`; a (code, file) pair is reported once with the total count and the first raw-text line (or line 0 if matched only after normalisation).
- `walk(root)`: `os.scandir` + `lstat`; reparse/symlink check on every entry including `skills/<dir>` and `registry/*`; filename regex; case-collision check per folder; never descends into a link.
- `lint_skill`, `lint_registry`, `lint_repo` (+ duplicates, tokens), `render_text`, `render_json`, `main`.
- Output via `sys.stdout.buffer.write(text.encode("utf-8"))`.

## Interfaces
Per spec rev 3. Finding = `(level, code, path, line, message)`; path POSIX-relative to ROOT.

## Error handling
Any uncaught exception → print `ERROR E-INTERNAL -:0: lint crashed` to stderr and exit 1 (fail closed). Usage errors → exit 2.

## Verification strategy
`tests/test_lint.py` (unittest). Helper `make_repo(tmp, skills={name: {files}}, registry={name: text})`.
1. Directed: one trigger and one absent test per code (enforced by a meta-test that walks `CODES`).
2. Negative/boundary list from the spec, each a named test.
3. Property tests, seeds 1–200: random clean ASCII/Latin text; insert one char from each hidden class at a random index into a random file kind (body, frontmatter value, references, registry); expect E-HIDDEN at that file. Clean texts expect no E-HIDDEN.
4. Oracle: literal range table in the test (transcribed from Unicode DerivedCoreProperties Default_Ignorable_Code_Point + Cc + listed Lo fillers + variation selectors) compared with the implementation's `is_hidden` over all code points except surrogates; TAB/LF/CR excluded.
5. Scoreboard helper `assertFindings(actual, expected_set_of(code, path))`: missing or extra findings fail.
6. Sample-skill regression: exact pinned set from the spec.
7. Determinism: run lint twice in subprocesses; compare stdout bytes; JSON parses and has `version: 1`.
8. Mutation qualification: for each code in `CODES`, monkeypatch the check function for that code to return nothing and confirm at least one test fails (run as a separate test class).
9. Windows junction test runs only on Windows (`mklink /J` via `subprocess`, skipped elsewhere); POSIX symlink test skipped where `os.symlink` is not permitted.

## Risks
False positives on real skills → pinned sample set + code-shaped patterns. Unicode table drift → hard-coded table, oracle in test. Windows path quirks → POSIX relpaths, listdir exact match.

## Sequence (tests first per step)
1. CODES, read_text, hidden table. 2. strict parser. 3. skill structure + name/desc/tools. 4. registry + capability. 5. walk/filename/symlink. 6. patterns. 7. tokens/duplicates. 8. CLI/render. 9. qualification.

## Budget
About 350 lines implementation, about 500 lines tests.
