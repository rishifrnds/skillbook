# REQ-F12 plan — v2 (after round 2; changes over v1)
- `catalog_refusals` covers all four rendered fields plus verified_* format rules.
- Mutation seam: catalog behaviour is exercised by named mutants implemented in `tests/test_catalog_mutation.py` by monkeypatching small module-level helpers (`md_escape`, `F010_RE`, `collect`, sort key function, `lint_gate`, `check_catalog`, `write_catalog`, `load_cfg`); each mutant must be killed by a test whose name carries the mutant tag.
- Golden helper fails when UPDATE_GOLDEN rewrites changed bytes (F05's helper unchanged).
- Fixture `tests/fixtures/catalog/` (≥3 domains, sort collisions, every capability, verified/unverified).
- `.gitignore`: `CATALOG.md.*.tmp`.
- Budget: ~170 lines implementation, ~450 lines tests.
