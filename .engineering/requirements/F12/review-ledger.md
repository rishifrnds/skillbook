# REQ-F12 review ledger

| Finding | Round | Severity | Finding (short) | Resolution | Status |
|---|---|---|---|---|---|
| R1-01 | 1 | critical | autocrlf turns CATALOG.md CRLF → --check always fails | `.gitattributes CATALOG.md text eol=lf` + test; byte-exact compare | ACCEPTED_AND_FIXED |
| R1-02 | 1 | high | `labels=` dropped for non-triagers; search misses | Label in template front matter; `in:title` search; prefix-match limit documented | ACCEPTED_AND_FIXED |
| R1-03 | 1 | high | GFM autolinks emails/www/URLs despite escaping | F010 refusal of `://`, `www.`, `@`, `#<digit>` in description/owner; F007 reworded | ACCEPTED_AND_FIXED |
| R1-04 | 1 | medium | Over-escaping hurts search and tokens | Reduced set; `\&` | ACCEPTED_AND_FIXED |
| R1-05 | 1 | medium | Round-trip parser is not a renderer model | Cell invariants + hand-derived CommonMark cases; host output = Confirm | ACCEPTED_AND_FIXED |
| R1-06 | 1 | medium | --check needs identical URL | `skillbook.cfg repo_url`, flag overrides | ACCEPTED_AND_FIXED |
| R1-07 | 1 | medium | Concurrent PR conflicts; one table at 300 skills | Workflow rule; per-domain sections with index | ACCEPTED_AND_FIXED |
| R1-08 | 1 | medium | Temp-file handling and Windows PermissionError | O_EXCL random temp, finally-unlink, message; crash tests dropped | ACCEPTED_AND_FIXED |
| R1-09 | 1 | medium | collect must normalise like lint; shared splitter | Shared helper + same normalisation | ACCEPTED_AND_FIXED |
| R1-10 | 1 | low | Empty skills/ without registry contradiction | Stated: lint 0 errors → "No skills yet." | ACCEPTED_AND_FIXED |
| R1-11 | 1 | low | Cannot know Cursor marketplace status | Static sentence in F001 | ACCEPTED_AND_FIXED |
| R1-12 | 1 | low | Links GitHub-only | Stated; fallback for other hosts | ACCEPTED_AND_FIXED |
| R2-01 | 2 | high | Verified column unescaped/unrefused | All rendered fields escaped + F010; format rules for verified_* | ACCEPTED_AND_FIXED |
| R2-02 | 2 | high | Reference parser can share backslash bug | Pair-consuming scanners; literal vectors; backslash-forced property seeds | ACCEPTED_AND_FIXED |
| R2-03 | 2 | high | Dropped skill/domain passes; thin fixture | Bijection checks; dedicated fixture; named mutants | ACCEPTED_AND_FIXED |
| R2-04 | 2 | medium | Link rule not executable | Line patterns; link count and target forms; host render = Confirm | ACCEPTED_AND_FIXED |
| R2-05 | 2 | medium | --check shares renderer | Byte-level subprocess cases | ACCEPTED_AND_FIXED |
| R2-06 | 2 | medium | UPDATE_GOLDEN passes unconditionally | Fails when bytes change | ACCEPTED_AND_FIXED |
| R2-07 | 2 | medium | Write tests unspecified | Real Windows PermissionError; mocks; no tmp leftover | ACCEPTED_AND_FIXED |
| R2-08 | 2 | low | tmp leftover committable | .gitignore entry + test | ACCEPTED_AND_FIXED |
| R2-09 | 2 | low | Case-insensitive www; cfg edge exits | Specified | ACCEPTED_AND_FIXED |
| R3-01 | 3 | high | Summary and counts conflict on every PR; misleading token total | F002 removed; index without counts | ACCEPTED_AND_FIXED |
| R3-02 | 3 | high | F010 should also be a lint error at author time | User approved 2026-12-14: lint E-CATALOGTEXT (F05-CR1, rules 2) via shared check; catalog backstop kept | ACCEPTED_AND_FIXED |
| R3-03 | 3 | medium | F010 false refusals; advice | Rewording advice; registry template comment | ACCEPTED_AND_FIXED |
| R3-04 | 3 | high | No carrier for --check without CI | PR template line; stale-page sentence | ACCEPTED_AND_FIXED |
| R3-05 | 3 | medium | GitLab URL yields wrong links | GitHub-only stated; Confirm row | ACCEPTED_AND_FIXED |
| R3-06 | 3 | medium | Overbuilt for pilot | Listed cuts | ACCEPTED_AND_FIXED |
| R3-07 | 3 | low | catalog.json scope creep | Agent pointer line | ACCEPTED_AND_FIXED |
| R3-08 | 3 | low | Mode B skills missing | PR invitation line | ACCEPTED_AND_FIXED |
| R3-09 | 3 | low | Staleness marker silently dropped | Exclusion stated | ACCEPTED_AND_FIXED |

## Independent audit (post-implementation)
Verdict: AUDIT PASS WITH FINDINGS; no defect against frozen rev 4. A-01..A-04 fixed (defects.md). Known limits recorded (spec "Known limits"): `$…$` may render as math on GitHub; GitHub-style references (`GH-12`, commit SHAs, custom autolinks) are not refused; a hardlinked CATALOG.md is written through; a blank owner shows an empty cell (lint flags it F-PLACEHOLDER); the plain write is not atomic (rev 4 cut). Host rendering of `$` and references → Confirm H3.
