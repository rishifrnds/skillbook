# REQ-F12 defects

| ID | Found by | Symptom | Root cause | Fix | Status |
|---|---|---|---|---|---|
| T-01 | test run | test_line_patterns failed on "## Before you build a new skill" | Test's allowed-line list omitted the static heading | Pattern added | fixed (test defect) |
| T-02 | test run | F010 "#<number>" cases stopped at the lint gate | Trigger "issue #12" contains " #", which the strict parser already rejects (YAML comment) — refusal path never reached | Trigger changed to "item (#12)" | fixed (test defect) |
| T-03 | test run | determinism byte check | Assertion expected the footer to end ".`" ; it ends "`." | Assertion corrected | fixed (test defect) |
| Q-01 | mutation qualification | `--check` always-0 mutant survived | All --check assertions ran in subprocesses, outside the mutant's reach; in-process path unproven | In-process `--check` assertions added beside subprocess ones | fixed (verification gap) |
| A-01 | independent audit | Verified-column escaping untested; invariant scan covered cells 1-2 only | Test gap | test_verified_cell_escaped_and_all_cells_clean (cells 1-4) | fixed (verification gap) |
| A-02 | independent audit | `--check` with a plain lint error untested | Test gap | Stray-file lint error case in test_CHECK_fails_on_lint_error_or_refusal (subprocess + in-process) | fixed (verification gap) |
| A-03 | independent audit | Catalog crash printed "lint crashed" | Shared fail-closed handler | Message names the command | fixed |
| A-04 | independent audit | Repo URL accepted `.`/`..` segments and port 99999 | Spec regex too loose (maintainer input) | Reject dot segments and ports > 65535 | fixed |
