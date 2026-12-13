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
