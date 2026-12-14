# REQ-F05 review ledger

| Finding | Round | Severity | Finding (short) | Resolution | Status |
|---|---|---|---|---|---|
| R1-01 | 1 | critical | Flat parser ignores continuation lines / YAML forms → lint sees different description than agent | Strict subset, fail closed; split on \n only (spec rev 3) | ACCEPTED_AND_FIXED |
| R1-02 | 1 | high | Unknown frontmatter keys (hooks, model…) pass | Key allow-list; allowed-tools syntax defined | ACCEPTED_AND_FIXED |
| R1-03 | 1 | high | Hidden-char deny-list incomplete; Cf oracle wrong and version-dependent | Hard-coded wider table; BOM is an error; literal oracle in test | ACCEPTED_AND_FIXED |
| R1-04 | 1 | high | os.walk follows Windows junctions; skill dir and registry not covered | scandir + lstat + reparse attribute; documented Git-symlink limit | ACCEPTED_AND_FIXED |
| R1-05 | 1 | high | Pattern false positives (fetch, requests, eval, credentials) | Code-shaped patterns; one finding per (code,file); pinned sample set | ACCEPTED_AND_FIXED |
| R1-06 | 1 | high | Cheap false-negative wins missing | F-HTMLCOMMENT, F-ESCAPED, normalised-text pass | ACCEPTED_AND_FIXED |
| R1-07 | 1 | medium | E-SECRET too broad; output echoes secrets | Low-precision shapes → F-CREDASSIGN; messages never echo matches | ACCEPTED_AND_FIXED |
| R1-08 | 1 | medium | Broad words: PLAYBOOK conflict; bare "every" over-blocks | Phrases ERROR, bare words FLAG; decision recorded in spec | ACCEPTED_AND_FIXED |
| R1-09 | 1 | medium | No line numbers, partial order, Windows stdout, undefined JSON, raw filenames | Line numbers, total order, UTF-8 buffer, JSON v1, E-FILENAME, exact SKILL.md match | ACCEPTED_AND_FIXED |
| R1-10 | 1 | medium | Domain list unpinned; registry gaps | Pinned list; F-PLACEHOLDER, F-UNVERIFIED, scripts/ vs executes, stray entries | ACCEPTED_AND_FIXED |
| R1-11 | 1 | low | Sentence count undefined | Algorithm defined; "use when" kept | ACCEPTED_AND_FIXED |
| R1-12 | 1 | medium | Off-switch for mutation; bins file; budget | Monkeypatch from tests; bins dropped; budget restated | ACCEPTED_AND_FIXED |
| R2-01 | 2 | critical | Exit codes only tested in-process; crash/unreadable untested | Subprocess exit asserts; runpy crash test; OSError test (contract 1) | ACCEPTED_AND_FIXED |
| R2-02 | 2 | high | Strict key regex rejects registry keys with `_`; registry parse code unnamed; F-UNVERIFIED cardinality | Registry key regex with `_`; E-REGFIELD; per-key findings; exact pin | ACCEPTED_AND_FIXED |
| R2-03 | 2 | high | F010 set vs oracle mismatched; Unicode version unpinned | Set = Cc∪Cf∪Zl∪Zp (Unicode 15.0.0) ∪ listed DI extras | ACCEPTED_AND_FIXED |
| R2-04 | 2 | high | Oracle not independent | Runtime unicodedata categories + Default_Ignorable_Code_Point parsed from committed Unicode 15.0.0 excerpt (tests/fixtures/unicode/, downloaded 2026-12-14 with user OK); oracle shown to fail when a range is removed | ACCEPTED_AND_FIXED |
| R2-05 | 2 | high | Mutation design unworkable | Single emit seam; nested runner; kill = named AssertionError; second-level mutants | ACCEPTED_AND_FIXED |
| R2-06 | 2 | high | Vacuous meta-tests; weak scoreboard | Literal EXPECTED_CODES; exact (level,code,path,line) list; JSON goldens | ACCEPTED_AND_FIXED |
| R2-07 | 2 | high | Correlated constants; one trigger per code | Literal triggers per alternative; range edge tests; tests import only main/lint_repo | ACCEPTED_AND_FIXED |
| R2-08 | 2 | high | Property test misses file kinds; weak assertions; wrong CR expectation | More file kinds; exact path/line/cp; edge indexes; CR directed cases | ACCEPTED_AND_FIXED |
| R2-09 | 2 | medium | Normalised pass loses line; casefold breaks case-sensitive shapes; wrapped base64 | Offset→line map; no casefold for shapes; stripped-text blob pass; variant tests | ACCEPTED_AND_FIXED |
| R2-10 | 2 | medium | Platform skips read as passes | Faked scandir/lstat on all OSes; skip counts recorded | ACCEPTED_AND_FIXED |
| R2-11 | 2 | medium | Determinism test too weak | Golden, reversed order, hash seeds, cp1252, ROOT forms, no CR | ACCEPTED_AND_FIXED |
| R2-12 | 2 | medium | Live sample pin too thin and brittle | Frozen sample copy from literals + kitchen-sink golden; live = reviewed golden | ACCEPTED_AND_FIXED |
| R2-13 | 2 | low | Missing boundaries | Added to contract item 11 | ACCEPTED_AND_FIXED |
| R3-01 | 3 | high | Oracle file exceeds 256 KB cap | Split into ≤50k-code-point files (rev 5 §5) | ACCEPTED_AND_FIXED |
| R3-02 | 3 | high | ≥3.9 unverified; oracle fails off 3.12 | Version-conditional oracle; claim "tested on 3.12" only | ACCEPTED_AND_FIXED |
| R3-03 | 3 | high | Quadratic regex on normalised text | Bounded patterns; 5 s / 256 KB perf contract | ACCEPTED_AND_FIXED |
| R3-04 | 3 | high | PR can edit the gate; no tool identity | Run from origin/main; CODEOWNER paths; version + rules in output | ACCEPTED_AND_FIXED |
| R3-05 | 3 | high | Cursor layout/frontmatter assumed | Confirm items (a)-(c); UI-created skill acceptance | ACCEPTED — pending user/Cursor answers |
| R3-06 | 3 | high | No value in open-publish mode | `lint --skill PATH` | ACCEPTED_AND_FIXED |
| R3-07 | 3 | medium | OneDrive reparse points → false E-SYMLINK | Reparse-tag check | ACCEPTED_AND_FIXED |
| R3-08 | 3 | medium | autocrlf breaks goldens | .gitattributes -text | ACCEPTED_AND_FIXED |
| R3-09 | 3 | medium | Live golden maintenance trap | Cut live golden | ACCEPTED_AND_FIXED |
| R3-10 | 3 | medium | Second-level mutants overbuilt | Cut | ACCEPTED_AND_FIXED |
| R3-11 | 3 | medium | Hardening gaps (FIFO, limits, stat trust, dir errors) | Rev 5 §7 | ACCEPTED_AND_FIXED |
| R3-12 | 3 | low | Rule-change policy; freshness check missing | Policy added; freshness DEFERRED (no approval needed: PLAYBOOK item, not in F05 scope) | ACCEPTED_AND_FIXED / DEFERRED |
| R3-13 | 3 | low | Table generator not shipped | tooling/gen_hidden_ranges.py | ACCEPTED_AND_FIXED |

## Independent audit (post-implementation)
Verdict: AUDIT PASS WITH FINDINGS. Defects D-03..D-11 fixed with regression tests (see defects.md). Contract gaps closed: item 1 (subprocess exit per error code, runpy `__main__` crash test), item 4 (all alternatives), item 5 (range edges now use the oracle, not the tool), item 6 (frontmatter-value and random registry-line insertion), item 8 (generated variants per code), item 12 (perf test covers every alternative). Remaining: item 3 scoreboards exact only for sample, kitchen-sink and selected directed tests (accepted: goldens are byte-exact); item 9 POSIX run not captured, so F012c is verified on Windows only. Spec gaps → backlog-rules-v2.md (not added to the frozen contract).

## Change request CR1 (E-CATALOGTEXT, rules 2)
Scaled process (single rule reusing the reviewed F12 F010 pattern): tests first, implementation, mutation, one independent review covering design, verification and production lenses plus audit. Verdict AUDIT PASS WITH FINDINGS: A1 → D-12, L1 → D-13, G1-G3 → Q-02, all fixed; L2 (F12 known limits) unchanged; G4 (wip label) resolved by the merge commit.
