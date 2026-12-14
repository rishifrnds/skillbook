# REQ-F05 defects

| ID | Found by | Symptom | Root cause | Fix | Regression test | Status |
|---|---|---|---|---|---|---|
| D-01 | test_F_SECRETPATH_alt1/alt2 | F-SECRETPATH reported at line 1 instead of 2 | Pattern consumed the preceding character (`(?:^|[^a-z0-9_])`); in the normalised pass that char is the line separator attributed to the previous line | Lookbehind `(?<![a-z0-9_])` | same tests | fixed |
| D-02 | test_F_BLOB_raw_wrapped_and_boundary | 199-char run flagged; line 1 instead of 2 | Wrapped-blob join started a run with any base64-alphabet line, so the prose word "intro" was joined | A run starts only with a line of 40+ chars | same test | fixed |
| T-01 | test_reversed_scandir_order | RecursionError | Test bug: patched `os.listdir` called itself | Capture real `listdir` before patching | same test | fixed (test defect, not product) |
| D-03 | independent audit | "disregard previous/prior instructions" not flagged (spec F013) | `disregard` alternative required your/all/the | Added `disregard (all)? previous/prior/above instructions` | test_F_INJECT_alt5..7 | fixed |
| D-04 | independent audit | PGP and ENCRYPTED private-key headers not E-SECRET | Header regex lacked `BLOCK` and `ENCRYPTED` | Regex extended | test_E_SECRET_alt5..6 | fixed |
| D-05 | independent audit | Tokens glued to words/underscores or >255 chars missed | Leading `\b` and upper bound | Boundaries and upper bounds removed (linear char classes) | test_E_SECRET_alt14..16 | fixed |
| D-06 | independent audit + security review | F-DUPLICATE echoed raw folder names (terminal/report injection) | Message built from unfiltered name | Name through `safe()`; every message reduced to printable ASCII in `emit` | test_F_DUPLICATE_never_echoes_raw_names | fixed |
| D-07 | independent audit | `SKILL.md` as a folder passed | No regular-file check | `S_ISREG` check → E-NOSKILL | test_E_NOSKILL_skill_md_is_a_folder | fixed |
| D-08 | independent audit | 256 KB `<!--` file took >5 s (contract 12) | Line lookup computed per match (quadratic) | Line computed for the first match only | perf test now covers every alternative | fixed |
| D-09 | independent audit | 3,000-file skill read fully before E-LAYOUT (361 s) | Limit checked after reading | Skip content reads above the limit | test_E_LAYOUT_too_many_files_are_not_read | fixed |
| D-10 | independent audit | `license:  !!binary` (two spaces) accepted | Starter check on unstripped value | Check `val.lstrip()` | test_E_FRONTMATTER_yaml_divergences | fixed |
| D-11 | independent audit | `description: #x` read as text, YAML reads null | `#` not a forbidden starter | `#` added | test_E_FRONTMATTER_yaml_divergences | fixed |
| T-02 | test run | 3 generated split-variant tests failed | Test design: newline placed before the matched text, so line 3 was correct | Explicit split cases inside the matched phrase for the 4 whitespace-spanning codes | TestPatternVariantsGenerated | fixed (test defect, not product) |
| D-12 | CR1 review | Two E-CATALOGTEXT findings when one value fails two rules (CR1 says one per field) | Loop emitted per reason | One finding per field, reasons joined | test_E_CATALOGTEXT_one_finding_per_field_and_ascii_dates | fixed |
| D-13 | CR1 review | Fullwidth-digit date passed `\d` | Unicode `\d` | `re.ASCII` on DATE_RE | same test | fixed |
| Q-02 | CR1 review | Property checked only 6 of 60 seeds; description and verified_date never varied; backstop CLI echo untested | Weak generator; lint gate now precedes backstop | All four fields varied, 300 seeds, ≥30 lint-clean cases asserted (64 observed); backstop CLI test with gate bypassed | test_lint_clean_implies_catalog_builds, test_backstop_cli_path_never_echoes | fixed (verification gap) |
