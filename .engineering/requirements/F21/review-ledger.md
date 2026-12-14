# REQ-F21 review ledger

| Finding | Round | Severity | Finding | Resolution | Status |
|---|---|---|---|---|---|
| R1-01 | 1 | high | Window gameable by omitting a week | W-2..W, absent = not met | ACCEPTED_AND_FIXED |
| R1-02 | 1 | medium | INSUFFICIENT burns the rerun | NOT READY verdict | ACCEPTED_AND_FIXED |
| R1-03 | 1 | medium | Unanimity disclosure; PULSE storage | met/not met only; --counts; never committed; Confirm residual | ACCEPTED_AND_FIXED |
| R1-04 | 1 | medium | Tasks vs skills | Distinct skills; reuse analyse() | ACCEPTED_AND_FIXED |
| R1-05 | 1 | low | 50% interpretation | Clarification recorded | ACCEPTED_AND_FIXED |
| R1-06 | 1 | low | Weeks 5-8 undefined | Weeks 1-4 only | ACCEPTED_AND_FIXED |
| R1-07 | 1 | low | Evidence provenance | Footer; PR-reviewed file; no git derivation | ACCEPTED_AND_FIXED |
| R2-01 | 2 | high | Week rules contradict | Weeks 1-4; fixed window; NOT READY; no INSUFFICIENT | ACCEPTED_AND_FIXED |
| R2-02 | 2 | high | Output contradicts privacy | Default N of 3; --counts only | ACCEPTED_AND_FIXED |
| R2-03 | 2 | medium | No GO/NOT READY golden | Goldens + one-criterion variants | ACCEPTED_AND_FIXED |
| R2-04 | 2 | medium | Boundary vectors | As listed | ACCEPTED_AND_FIXED |
| R2-05 | 2 | medium | Criterion 3 rules | Any-task-per-skill; vectors | ACCEPTED_AND_FIXED |
| R2-06 | 2 | medium | Evidence grammar | Pinned; file order | ACCEPTED_AND_FIXED |
| R3-01 | 3 | medium | PULSE home | Outside repo; .gitignore | ACCEPTED_AND_FIXED |
| R3-02 | 3 | medium | F19 hand-off | Header is the contract; manual rows | ACCEPTED_AND_FIXED |
| R3-03 | 3 | low | Verdict last | Verdict first | ACCEPTED_AND_FIXED |
| R3-04 | 3 | low | --counts in chat | Header line | ACCEPTED_AND_FIXED |
| R3-05 | 3 | low | yes/no casing | Message | ACCEPTED_AND_FIXED |
| R3-06 | 3 | low | Rerun accounting | Confirm | ACCEPTED (Confirm) |

Process note: rounds 2 and 3 were run by one reviewer in a single pass (two separate sections) rather than two sequential reviews; recorded as a deviation from project_execution_prompt.md §14.

## Independent audit (post-implementation)
AUDIT PASS WITH FINDINGS; template verdict recomputed by hand = golden. Fixed: GO and NOT READY goldens; subprocess exit-code tests; tests for NO TOKEN CLAIM not counting, full file order, outside reach failing criterion 4, unknown item, outside > reported; non-UTF-8 SKILL.md now exit 2 (also fixes measure). Limits recorded: omitting week 4 keeps NOT READY; first run vs rerun not detectable (Confirm); only pulse.csv names are git-ignored; unanimity residual (Confirm).
