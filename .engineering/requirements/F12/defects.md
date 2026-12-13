# REQ-F12 defects

| ID | Found by | Symptom | Root cause | Fix | Status |
|---|---|---|---|---|---|
| T-01 | test run | test_line_patterns failed on "## Before you build a new skill" | Test's allowed-line list omitted the static heading | Pattern added | fixed (test defect) |
| T-02 | test run | F010 "#<number>" cases stopped at the lint gate | Trigger "issue #12" contains " #", which the strict parser already rejects (YAML comment) — refusal path never reached | Trigger changed to "item (#12)" | fixed (test defect) |
| T-03 | test run | determinism byte check | Assertion expected the footer to end ".`" ; it ends "`." | Assertion corrected | fixed (test defect) |
| Q-01 | mutation qualification | `--check` always-0 mutant survived | All --check assertions ran in subprocesses, outside the mutant's reach; in-process path unproven | In-process `--check` assertions added beside subprocess ones | fixed (verification gap) |
