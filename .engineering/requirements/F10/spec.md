# REQ-F10 (incl. F11) — `skillbook.py measure`: paired-run token and turn analysis

Revision 1 (2026-12-14). Path: full lifecycle (ADR-005). Source: PLAYBOOK v0.6 §9 Phase 0 step 5 (paired runs, coin-flip order, price-weighted tokens, 7-of-8 sign test, overhead, net saving, report every task), §9 Phase 0 exit, §9 Phase 1 step 7 and stop/go, §11 metrics; review round 2 of the playbook (METR caution: self-reported time is not evidence). Risk tier: **medium** (its numbers back the program's claims to management).

## Interface
`python scripts/skillbook.py measure PAIRS.csv --prices PRICES.csv [--overhead OVERHEAD.csv] [--root ROOT] [--json]`
- Reads only; writes nothing; never reads prompts or outputs.
- **PAIRS.csv** header exactly: `task,pair,arm,order,model,input_tokens,output_tokens,cache_write_tokens,cache_read_tokens,checks_passed,checks_total,human_turns`.
  - `task` `[a-z0-9-]{1,64}`; `pair` positive integer; `arm` ∈ {prompt, skill}; `order` ∈ {1, 2} (which ran first); `model` `[A-Za-z0-9._:-]{1,64}`; token counts and turns non-negative integers; `checks_passed` ≤ `checks_total`; `human_turns` ≤ 5 (playbook cap).
  - Each (task, pair) has exactly one prompt row and one skill row with orders {1, 2}. All rows of a task use one model ("restart the set if the model changes").
- **PRICES.csv** header exactly: `model,input,output,cache_write,cache_read,price_date` — USD per million tokens; `price_date` YYYY-MM-DD.
- **OVERHEAD.csv** (optional) header exactly: `task,skill,sessions_per_week,uses_per_week,mistrigger_body_tokens_per_week`; `skill` must be a folder in `ROOT/skills/`.

## Computation (per task)
- Price-weighted cost of a run = Σ category tokens × price / 1e6 (input, output, cache_write, cache_read); raw total tokens also reported.
- Paired difference d = cost(prompt) − cost(skill) (positive = skill cheaper). Wins = pairs with d > 0; losses d < 0; ties d = 0 are excluded from the sign test.
- Sign test (one-sided, H1: skill cheaper): p = Σ_{k=wins}^{n} C(n,k) / 2^n with n = wins + losses; exact rational arithmetic.
- Median paired difference (cost; and human turns, prompt − skill); median of paired differences, not difference of medians.
- Checks: total `checks_passed` per arm across pairs; "checks not lower" iff skill total ≥ prompt total.
- **Token verdict**: PASS iff number of complete pairs ≥ 8, p ≤ 0.05 and checks not lower. With 8 pairs this is "skill cheaper in ≥ 7 of 8" (p = 9/256 ≈ 0.035). Otherwise FAIL or INSUFFICIENT (fewer than 8 pairs).
- **Overhead** (if given): description tokens of the skill = ceil(chars/4) (same estimate as lint); weekly overhead cost = (description tokens × sessions_per_week + mistrigger_body_tokens_per_week) × input price / 1e6; weekly saving = median d × uses_per_week; **net weekly saving** = saving − overhead. Net verdict POSITIVE / NOT POSITIVE.
- Report every task present, including FAIL and INSUFFICIENT.

## Output
Text table per task (pairs, wins/losses/ties, p, median cost difference, median turn difference, checks prompt/skill, token verdict, net weekly saving if overhead) and a footer with the price-sheet dates used; `--json` with the same fields (`version: 1`). Deterministic: tasks sorted; numbers formatted with fixed precision; p printed as an exact fraction and a decimal.

## Errors
Any malformed file, header, row, duplicate, missing arm, order clash, model change within a task, unknown model price, or unknown skill → message naming file, line and field (never cell text beyond field name), exit 2; nothing printed as results. Exit 0 otherwise (the verdicts are data, not failures).

## Acceptance
Directed tests per rule; independent reference for the sign test (enumerate all 2^n sign assignments for n ≤ 16 and compare with the formula); property tests (random valid data sets; swapping arms flips d's sign and wins↔losses; scaling all prices by k scales costs by k and leaves p unchanged); worked example from the playbook (8 pairs, 7 wins → PASS, p = 9/256; 6 wins → FAIL; 7 pairs → INSUFFICIENT; checks lower → FAIL); overhead arithmetic vectors; every error path; golden output for a fixture; mutation of each verdict condition killed.
