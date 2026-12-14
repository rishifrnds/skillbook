# REQ-F14 review ledger

| Finding | Round | Severity | Finding | Resolution | Status |
|---|---|---|---|---|---|
| R1-01 | 1 | high | discover -t . fails (tests not a package) | `discover -s tests` | ACCEPTED_AND_FIXED |
| R1-02 | 1 | high | PR can edit gate.yml (workflow from merge commit) | Documented limit; CODEOWNERS /.github/ + F15 protection | ACCEPTED (limit) |
| R1-03 | 1 | medium | Acceptance runs cannot trigger | push any branch + workflow_dispatch | ACCEPTED_AND_FIXED |
| R1-04 | 1 | medium | PR head not pinned | head.sha || github.sha; gate ref: main | ACCEPTED_AND_FIXED |
| R1-05 | 1 | low | Concurrency cancels main runs | cancel only for PRs | ACCEPTED_AND_FIXED |
| R1-06 | 1 | low | YAML test missing security asserts | Added | ACCEPTED_AND_FIXED |
| R2-01 | 2 | high | Deny-list structure test bypassable | Allow-list test | ACCEPTED_AND_FIXED |
| R2-02 | 2 | high | Gate-from-main never tested | Neutered-gate negative branch | ACCEPTED_AND_FIXED |
| R2-03 | 2 | medium | Runs don't prove commits | Print SHAs; record step/finding | ACCEPTED_AND_FIXED |
| R2-04 | 2 | medium | pull_request path unexercised | Marked unverified pending user OK for a PR | ACCEPTED (unverified, user decision) |
| R2-05 | 2 | low | catalog --check failure untested | Stale-catalog negative commit | ACCEPTED_AND_FIXED |
| R2-06 | 2 | info | Fork push uses fork main | Documented | ACCEPTED (documented) |
| R2-07 | 2 | medium | Silent skips | -v; per-OS skip record | ACCEPTED_AND_FIXED |
| R3-01 | 3 | high | node20 actions EOL | node24 pins v7.0.1 / v7.1.0 | ACCEPTED_AND_FIXED |
| R3-02 | 3 | high | Company host migration | Host migration Confirm list | ACCEPTED (Confirm) |
| R3-03 | 3 | medium | Check names unstated contract | Names listed and asserted | ACCEPTED_AND_FIXED |
| R3-04 | 3 | medium | Duplicate runs push+PR | Narrow push to main before merge | ACCEPTED_AND_FIXED |
| R3-05 | 3 | medium | Allow-list maintenance | Golden comparison | ACCEPTED_AND_FIXED |
| R3-06 | 3 | low | Negative branches lifecycle | f14-neg-*, deleted, recorded | ACCEPTED_AND_FIXED |
| R3-07 | 3 | low | Single CODEOWNER vs required review | F15 note | ACCEPTED (F15) |
| R3-08 | 3 | info | Python 3.12 load-bearing | Stated | ACCEPTED_AND_FIXED |
