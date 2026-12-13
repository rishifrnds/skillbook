# REQ-F05 implementation plan — v2 (after round 2)

Spec: rev 4 (its "Verification contract" section is now the frozen test plan). This file lists only the changes from plan-v1; everything else in v1 stands.

## Architecture changes
- **Single `emit(findings, code, path, line, msg)`**: every check reports through it. Level comes from the code table. This is the mutation seam (contract item 7).
- **Hidden table**: `HIDDEN_RANGES` is a literal tuple of `(start, end)` generated once by a throw-away script on Python 3.12 / Unicode 15.0.0 (Cc ∪ Cf ∪ Zl ∪ Zp) plus the Default_Ignorable extras from the spec; the generator script is not shipped. `is_hidden(cp)` = bisect over the tuple.
- **Registry parser** uses its own key regex `^[a-z][a-z_]*:` (R2-02).
- **Pattern engine**: per-line raw pass; whole-file normalised pass with an offset→line map built from NFKC per line (NFKC is applied line by line so offsets map back; whitespace collapsing joins lines for the split-across-newline case, keeping the map); F-BLOB on whitespace-stripped text with its own map; case-sensitive shapes skip casefolding.
- **Reading**: `open(..., "rb")` inside `read_text`; any `OSError` → E-BINARY (R2-01).
- **Main guard**: `if __name__ == "__main__": sys.exit(main())`, asserted by subprocess tests.

## Test layout
- `tests/test_lint.py`: directed, negative, boundary, property, oracle, determinism, platform-fake classes.
- `tests/test_lint_mutation.py`: nested runner over the classes above, emit-drop mutants per code, pattern-entry and hidden-range deletion mutants.
- `tests/golden/`: `sample.json` (frozen sample copy), `kitchen_sink.json`, `live.txt` (live `skills/`, reviewed).
- Fixtures built in temp dirs from literals; golden files regenerated only by an explicit `--update-golden` flag in the test runner, and every regeneration is reviewed in the diff.

## Budget
About 400 lines implementation, about 700 lines tests.
