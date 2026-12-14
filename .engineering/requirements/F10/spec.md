# REQ-F10 (incl. F11) — `skillbook.py measure`: paired-run token and turn analysis

Revision 4 — FROZEN (2026-12-14; after rounds 1–3). Later amendments supersede earlier text; rev 3 §10 as amended by rev 4 replaces the original Acceptance section. Path: full lifecycle (ADR-005). Source: PLAYBOOK v0.6 §9 Phase 0 step 5 (paired runs, coin-flip order, price-weighted tokens, 7-of-8 sign test, overhead, net saving, report every task), §9 Phase 0 exit, §9 Phase 1 step 7 and stop/go, §11 metrics; review round 2 of the playbook (METR caution: self-reported time is not evidence). Risk tier: **medium** (its numbers back the program's claims to management).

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

## Rev 2 amendments (round 1)
1. **Ties count as non-wins.** p = Σ_{k=wins}^{N} C(N,k) / 2^N with N = number of complete pairs. Vectors: 7W+1T → PASS (p = 9/256); 6W+2T → FAIL. (R1-01)
2. **Exactly 8 pairs**, numbered 1–8. Fewer → INSUFFICIENT; more, or numbers outside 1–8 → error (exit 2). No optional stopping. (R1-02)
3. **Token columns are disjoint** and together cover the whole run across all turns: `input_tokens` = uncached input only (subtract cached tokens if the tool reports them inside input); `cache_read_tokens`, `cache_write_tokens` separate; `output_tokens` includes reasoning tokens. `cache_write` price = the rate actually billed; if two rates occur, use the higher. **Confirm** each approved tool's usage format when filling INSTALL.md. (R1-03)
4. `human_turns` is 1–5; 5 if the checks never all pass. `checks_passed` is the final count; `checks_total` is constant within a task (else error); `human_turns` < 5 with `checks_passed` < `checks_total` is an error. Report capped-and-failed runs per arm. (R1-04)
5. **Exact arithmetic**: prices parsed as decimal strings into `fractions.Fraction`; cost, d, medians and means exact; rounding only when printing. Even-count median = mean of the two middle values. (R1-05)
6. The median d is the verdict and reported statistic; also print mean d and net weekly saving by mean. (R1-06)
7. Overhead output labelled "estimate: input price, once per session, chars/4". One OVERHEAD row per task; the task must exist in PAIRS; prices are that task's model. (R1-07)
8. Report "skill-first k/8" per task (no gate). (R1-08)

## Rev 3 amendments (round 2)
1. **Sign-test literal table** (N = 8, wins 0..8): `1/1, 255/256, 247/256, 219/256, 163/256, 93/256, 37/256, 9/256, 1/256`. Named mutants: K_PLUS1, K_MINUS1, N_EXCL_TIES, TWO_SIDED. At N = 8 "p ≤ 0.05" and "wins ≥ 7" are equivalent (stated, not a separate mutant). wins = 0 prints `1/1`. For INSUFFICIENT, p prints `n/a`. (R2-01)
2. **Price vectors**: prices input 3, output 15, cache_write 3.75, cache_read 0.30; four unit rows with 1,000,000 tokens in one category cost exactly 3, 15, 15/4, 3/10. Two models with different prices on two tasks. Overhead vector with input ≠ output price. Duplicate model in PRICES → error. Mutants COLSWAP_IN_OUT, COLSWAP_CACHE, PER_1K, FIRST_PRICE_ROW, OVERHEAD_OUTPUT_PRICE. Price 0 is allowed. (R2-02)
3. **Median vectors**: d in file order `100, −1, 4, −3, 20, 1, 10, 2` → median 3, mean 133/8; turn median vector giving 1/2; INSUFFICIENT with N = 1 and N = 3 (odd) medians. Mutants MED_LOWER, MED_UPPER, MED_UNSORTED, MED_AS_MEAN, MED_OF_ARMS. (R2-03)
4. **Number grammar** (ASCII): price `[0-9]{1,9}(\.[0-9]{1,6})?`; integers `0|[1-9][0-9]{0,11}`; pair `[1-8]`. Accept `3` = `3.00`, `0.30` = 3/10. Reject `1e-3`, `1/3`, `-1`, `+3`, ` 3 `, `1_000`, Arabic-Indic digits, `.5`, `3.`, `NaN`, `01`, empty. (R2-04)
5. **CSV dialect**: UTF-8 strict; one leading BOM accepted; LF or CRLF; no quoting (any `"` → error); field count must equal the header (trailing comma or extra column → error); blank lines → error except a single final newline; header-only PAIRS → error; missing or undecodable file → exit 2 without traceback. (R2-05)
6. **Errors**: report the first error only (order PAIRS, PRICES, OVERHEAD; then line; then column), formatted `<file as given>:<line>: <field>: <fixed reason>`, stdout empty, exit 2. Test plants `SENTINEL9F3` in every cell and header position and asserts it never appears in stdout or stderr. (R2-06)
7. **Skill names**: must match lint `NAME_RE` and ≤ 64 characters before any filesystem access, then be an exact-case entry of `os.listdir(ROOT/skills)`. Reject `../x`, `..\x`, `/abs`, `C:x`, `.`, `Seed-Skill`. Description tokens via lint's estimate (ceil(chars/4)); vectors 1, 4, 5 chars → 1, 1, 2; one non-ASCII description counts characters, not bytes. (R2-07)
8. **Printing**: USD to 6 decimals, p to 6 decimals, rounding half-even from the Fraction (never via float), no `-0.000000`. JSON: exact values as strings (e.g. `"9/256"`) plus decimal strings; counts as integers; sorted keys. Output written as UTF-8 bytes with LF. Vectors: 1/2000000 → `0.000000` or `0.000001` per half-even (0.0000005 → `0.000000`), −1/3 → `-0.333333`, 9/256 → `0.035156`. Golden files for text and `--json`. (R2-08)
9. **Verdict fixtures**: CHECKS_GT (7 wins, equal check totals → PASS; skill one lower → FAIL); NET_GE (saving = overhead exactly → NOT POSITIVE); NEG_MEDIAN (negative median × uses stays negative); 9 pairs and pair `0` → exit 2; ORDER_SWAPPED for skill-first k/8. (R2-09)
10. **Acceptance (replaces the original section)**: every vector and mutant in items 1–9 and rev 2; every error path in rev 2/3; golden text and JSON for a fixture; subprocess exit codes; property tests (arm swap negates d and swaps wins/losses; scaling all prices by k scales costs by k and leaves p unchanged) as supplements only. (R2-10)

## Rev 4 amendments (round 3) — FROZEN
1. **NO TOKEN CLAIM**: all four token cells empty on every row of a task → token verdict `NO TOKEN CLAIM`; cost, p and net print `n/a`; checks and turns still reported; no price needed for that task. Some token cells empty on a row, or a task mixing filled and empty rows → error. A total-only figure cannot be price-weighted: leave the cells empty. Never source numbers from the admin API (other people's data). A run's tokens are the sum of every request in that run. (R3-01)
2. **Excel hints** (still strict): header containing `;` → "semicolon-separated: save as comma CSV"; any `"` → "quoted field: remove number formatting"; bad date → "use YYYY-MM-DD". (R3-02)
3. **Prices**: `measurements/prices.csv` is committed before a task's first run and not changed during a set; the measurer copies the vendor's public price page. Footer: "prices as entered by the measurer: <model> (<price_date>); not checked." No clock-based staleness warning. (R3-03)
4. **Phase 1 layout**: one shared `measurements/pairs.csv`, `prices.csv`, `overhead.csv`; each measurer appends rows for their own task; task ids unique and generic (no customer, project or person names). Footer line: "token PASS with net POSITIVE: k of m tasks". "Measured by a non-author" is evidenced by PR history, not by the tool. (R3-04)
5. **Plain verdict line** per task (tokens PASS / FAIL / INSUFFICIENT / NO TOKEN CLAIM kept): "PASS: skill cheaper in 7 of 8 paired runs (3.5% likely by chance alone; exact 9/256); checks not lower." / "FAIL: cheaper in 5 of 8, needs 7" / "FAIL: checks lower (skill 30, prompt 32)" / "INSUFFICIENT: 5 of 8 pairs recorded." (R3-05)
6. **Template and how-to**: `templates/measurements/` (synthetic rows) and one-page `docs/MEASURE.md` (where numbers come from per tool — **Confirm**, summing requests, coin flip, text-format cells, deleting raw logs). (R3-06)
7. **Cuts**: `--json` and its rules (rev 3 item 8 JSON part), named mutants as an acceptance item (kept as rationale; the vectors remain required), property tests. (R3-07)

## Clarifications after the independent audit (not a contract change)
- Error order: PAIRS row errors in line order, then PAIRS pair-completeness errors, then PRICES errors, then "no price row" (reported at the first PAIRS line using that model), then OVERHEAD errors.
- p of 1 prints `1/1`; files over 4 MB are rejected (exit 2); impossible dates are rejected; NO TOKEN CLAIM prints `p = n/a` and, with an overhead row, `net weekly saving: n/a`; overhead root/skill problems are exit 2.
