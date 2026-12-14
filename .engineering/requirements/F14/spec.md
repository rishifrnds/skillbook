# REQ-F14 — CI: the skill gate on every pull request and push to main

Revision 4 — FROZEN (2026-12-14; after rounds 1–3). Later amendments supersede earlier text. Path: full lifecycle (ADR-005). Sources: PLAYBOOK v0.6 §7a items 2, 5 (CI as a required check where runners exist); F05 spec rev 5 amendment 3 (the gate of record runs from `origin/main` against the PR head, never the PR's own copy); F12 (`catalog --check`); docs/FEATURE_TRIAGE.md (approved secret scanner is a Synopsys **Confirm**, not part of F14). Risk tier: **medium-high** (CI on a public repo runs on pull requests from forks; a bad workflow can leak tokens or let a PR weaken its own gate).

## Behaviour
File `.github/workflows/gate.yml`:
- Triggers: `pull_request` (never `pull_request_target`) and `push` to `main`.
- Permissions: `contents: read` only; no secrets used; `persist-credentials: false` on checkout.
- Actions pinned by full commit SHA: actions/checkout v4.2.2 `11bd71901bbe5b1630ceea73d27597364c9af683`, actions/setup-python v5.3.0 `0b93645e9fea7318ecaed2b359559ac225c90a2b`; Python 3.12.
- Job **gate** (ubuntu-latest): check out `main` into `gate/` and the PR head (or the pushed commit) into `pr/`; run `python gate/scripts/skillbook.py lint pr` and `python gate/scripts/skillbook.py catalog pr --check`. The gate code always comes from `main`.
- Job **tests** (matrix ubuntu-latest and windows-latest, fail-fast off): check out the PR head and run `python -m unittest discover -s tests -t .` (the PR's own tests, for changes to the tooling). The ubuntu run is the POSIX evidence the F05 sign-off lacks.
- Concurrency: one run per ref, newer cancels older.
- Timeout: 20 minutes per job.

## Acceptance
- YAML structure test (stdlib only, no PyYAML in tests: a text-level parser of the fields above) asserting triggers, permissions, pinned SHAs, no `pull_request_target`, no `secrets.` use, gate job uses `gate/scripts/skillbook.py` against `pr`.
- A real run on GitHub for the F14 branch: both jobs green on push; recorded run URL in MEMORY.md.
- A negative run: a throwaway branch with a lint error makes the gate job fail (run URL recorded), then the branch is deleted.
- Independent review and audit.

## Exclusions
Secret scanner (needs Synopsys's approved tool; §3 row 9), branch-protection "required check" setting (F15, needs the user's OK to change repo settings).

## Rev 2 amendments (round 1)
1. Tests command: `python -m unittest discover -s tests` (237 tests, ~75 s locally). (R1-01)
2. **Known limit**: on `pull_request` GitHub runs the workflow file from the PR's merge commit, so a PR can edit `gate.yml` itself. "Gate from main" covers the gate *code*, not the workflow. Mitigation: code-owner review of `/.github/` (CODEOWNERS, F08) enforced by branch protection (F15, needs the user's OK). No `pull_request_target`. (R1-02)
3. Triggers: `pull_request`, `push` to **any branch**, and `workflow_dispatch`, so feature-branch pushes produce runs (acceptance needs no PR on the public repo). (R1-03)
4. Checkouts: `gate/` uses literal `ref: main`; `pr/` uses `ref: ${{ github.event.pull_request.head.sha || github.sha }}` (head commit, per F05 amendment 3). On a push to main both are the same commit (accepted). (R1-04)
5. Concurrency group per ref; `cancel-in-progress` only for pull requests. (R1-05)
6. Structure test also asserts `persist-credentials: false` on every checkout, the literal `ref: main` for `gate/`, and no `run:` line interpolating `${{ github.event.` or `github.head_ref`. (R1-06)

## Rev 3 amendments (round 2)
1. **Allow-list structure test** (regression guard only — it runs from the PR's own tree, see the R1-02 limit): top-level keys exactly `name, on, permissions, concurrency, jobs`; `permissions:` once at column 0 with the single child `contents: read`; `on` exactly `pull_request`, `push` (branches `**`), `workflow_dispatch`; job ids exactly `gate`, `tests`; every key in a fixed allowed set (no `if`, `continue-on-error`, `shell`, `defaults`, `working-directory`, `env`, `container`, `services`, `permissions` below column 0); every `uses:` one of the two pinned strings; every `run:` single-line and equal to one of the allowed literal commands; no block scalars (`|`, `>`), anchors (`&`, `*`, `<<:`); the file's list of `${{ … }}` expressions equals an exact expected list. (R2-01)
2. **Gate-from-main proof**: the negative branch commits both a lint error and a neutered `scripts/skillbook.py` (`main()` returns 0); the gate job must still fail at the lint step with the expected finding. (R2-02)
3. A step prints `git -C gate rev-parse HEAD` and `git -C pr rev-parse HEAD`; MEMORY.md records both SHAs (pr = pushed SHA, gate = main tip) and, for negative runs, the failing step and finding code. (R2-03)
4. The `pull_request` path (head.sha expression, cancel-in-progress) is **unverified** until a pull request is opened, which needs the user's OK on the public repo. (R2-04)
5. A second negative commit with only a stale `CATALOG.md` must fail the catalog step. (R2-05)
6. Pushes inside a fork run the fork's main as gate; that run is not the base repo's check (documented). (R2-06)
7. Tests run with `-v`; MEMORY.md records per-OS `Ran N` and skip reasons. Expected: ubuntu skips only the Windows-junction test; windows skips none. Any symlink, read-only or Unicode-table skip voids that OS's evidence. (R2-07)

## Rev 4 amendments (round 3) — FROZEN
1. Actions pinned to node24 releases: actions/checkout v7.0.1 `3d3c42e5aac5ba805825da76410c181273ba90b1`, actions/setup-python v7.1.0 `6d4fd22b20465ccc0f7354476588e8df7c9ca0e0` (both verified as commits). Acceptance: first run shows no deprecation annotation. Owner of SHA bumps: the program lead, on any deprecation annotation or quarterly. (R3-01)
2. **Structure test = golden comparison**: `.github/workflows/gate.yml` must equal `tests/golden/gate.yml` byte for byte; change procedure: edit both in one PR with code-owner review. Replaces the allow-list parser of rev 3 amendment 1 (same strictness, less code). Regression guard only (R1-02 limit). (R3-05)
3. Check names are a contract: `gate`, `tests (ubuntu-latest)`, `tests (windows-latest)`; asserted in the test; a rename is a coordinated F15 change. (R3-03)
4. Push trigger is `**` only for acceptance on the feature branch; before merge it is narrowed to `main` (golden updated in the same commit), so same-repo PR branches do not run twice. (R3-04)
5. Negative branches are named `f14-neg-*`, deleted after the runs, and an empty `git ls-remote --heads origin "f14-neg-*"` is recorded; MEMORY.md (not the expiring run URL) is the durable evidence. (R3-06)
6. Host migration (**Confirm**): runner labels on the company host (jobs queue forever if absent), actions mirror containing the pinned SHAs, Python tool cache or internet for setup-python, node24-capable runner, a non-root runner (root voids the read-only test). F15 marks nothing required on a host before one green run there. (R3-02)
7. Python 3.12 is load-bearing: the Unicode oracle asserts only at Unicode 15.0.0. (R3-08)
8. CODEOWNERS needs a second owner before required code-owner review (F15). (R3-07)

## Evidence: pull_request path (2026-12-14)
Test PR https://github.com/rishifrnds/skillbook/pull/1 (STATUS.md change only), run 49246756856, event pull_request: gate job checked out `ref: main` = 1f75bd6 and the PR head dfc2cc6; "Lint with the gate from main" summary 0 errors; "Catalog is current" passed; tests ubuntu (26s) and windows (56s) passed. Still unverified: fork PRs, company Git host.
