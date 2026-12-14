# REQ-F10 review ledger

| Finding | Round | Severity | Finding | Resolution | Status |
|---|---|---|---|---|---|
| R1-01 | 1 | high | Excluding ties passes 6 of 8 | Ties are non-wins, N = pairs | ACCEPTED_AND_FIXED |
| R1-02 | 1 | high | >=8 pairs allows optional stopping | Exactly 8 pairs | ACCEPTED_AND_FIXED |
| R1-03 | 1 | high | Token columns undefined (double count) | Disjoint definitions; Confirm per tool | ACCEPTED_AND_FIXED |
| R1-04 | 1 | medium | Turn cap / checks ambiguous | Rules + errors + capped-failed report | ACCEPTED_AND_FIXED |
| R1-05 | 1 | medium | Float costs | Fraction arithmetic | ACCEPTED_AND_FIXED |
| R1-06 | 1 | medium | Median x uses not a weekly total | Also mean and net-by-mean | ACCEPTED_AND_FIXED |
| R1-07 | 1 | low | Overhead assumptions unstated | Labelled; row rules | ACCEPTED_AND_FIXED |
| R1-08 | 1 | low | Order not surfaced | skill-first k/8 | ACCEPTED_AND_FIXED |
| R2-01 | 2 | high | Sign-test reference shares bugs | Literal table + named mutants | ACCEPTED_AND_FIXED |
| R2-02 | 2 | high | Price column mix-up survives properties | Unit price vectors + mutants | ACCEPTED_AND_FIXED |
| R2-03 | 2 | high | Median only even at N=8 | Asymmetric vector + odd INSUFFICIENT + mutants | ACCEPTED_AND_FIXED |
| R2-04 | 2 | high | Number grammar unpinned | ASCII grammar + reject vectors | ACCEPTED_AND_FIXED |
| R2-05 | 2 | medium | CSV dialect undefined | Dialect rules | ACCEPTED_AND_FIXED |
| R2-06 | 2 | medium | Error rule untestable | First error, format, sentinel test | ACCEPTED_AND_FIXED |
| R2-07 | 2 | medium | Skill path traversal/case | NAME_RE + exact listdir | ACCEPTED_AND_FIXED |
| R2-08 | 2 | medium | Printing/JSON non-deterministic | Half-even from Fraction, JSON strings, goldens | ACCEPTED_AND_FIXED |
| R2-09 | 2 | low | Verdict mutants need fixtures | Fixtures listed | ACCEPTED_AND_FIXED |
| R2-10 | 2 | low | Stale acceptance | Rewritten | ACCEPTED_AND_FIXED |
| R3-01 | 3 | high | No path when tool shows no split | NO TOKEN CLAIM mode | ACCEPTED_AND_FIXED |
| R3-02 | 3 | medium | Excel vs strict grammar | Hint reasons | ACCEPTED_AND_FIXED |
| R3-03 | 3 | medium | Prices unowned, post-hoc choice | Committed before runs; footer | ACCEPTED_AND_FIXED |
| R3-04 | 3 | medium | Phase 1 layout | Shared files; k of m footer | ACCEPTED_AND_FIXED |
| R3-05 | 3 | medium | Verdict wording | Plain line | ACCEPTED_AND_FIXED |
| R3-06 | 3 | low | No template/how-to | templates/measurements, docs/MEASURE.md | ACCEPTED_AND_FIXED |
| R3-07 | 3 | cut | Overbuilt items | --json, mutants-as-acceptance, properties cut | ACCEPTED_AND_FIXED |

## Independent audit (post-implementation)
PASS WITH FINDINGS; hand recomputation of the template matched the golden exactly. Fixed: (1) overhead root/SKILL.md problems now exit 2; (2) files over 4 MB rejected instead of truncated; (3) error order clarified and implemented; (4) p = 1 prints 1/1; (5) NO TOKEN CLAIM prints p/net n/a; (6) impossible dates rejected. Gaps closed: skill-first count, N=1 median, negative net, n/a lines, error order, root problems, oversize, sentinel in every pairs cell, __main__ guard at end. MEASURE.md: human_turns counts the first prompt; k-of-m needs overhead.csv.
