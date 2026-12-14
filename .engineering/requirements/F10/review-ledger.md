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
