# REQ-F21 — `skillbook.py stopgo`: the Phase 1 week-4 stop/go report

Revision 3 — FROZEN (2026-12-14; after round 1 and a combined rounds-2/3 review). Later amendments supersede earlier text. Path: full lifecycle (ADR-005). Source: PLAYBOOK v0.6 §9 Phase 1 steps 6–9 (pulse form privacy rules, stop/go criteria, rerun once), §7c (findings counted, never penalised), §11; F10 `measure` (reused for the token criterion). Risk tier: **medium** (decides whether the program continues; handles survey data about colleagues).

## Interface
`python scripts/skillbook.py stopgo --pulse PULSE.csv --evidence EVIDENCE.csv --pairs PAIRS.csv --prices PRICES.csv --overhead OVERHEAD.csv [--root ROOT]`
Read-only. Same strict CSV dialect, number grammar and error rules as `measure` (first error only, `<file>:<line>: <field>: <reason>`, never cell text, exit 2).

- **PULSE.csv** header exactly `week,sent,responses,used_yes`: one row per pilot week, `week` 1–8 (unique), `sent` ≥ 1 = people the form was sent to (pilot members cleared for the form), `responses` ≤ sent, `used_yes` ≤ responses. Team totals only: no per-person data exists in this format.
- **EVIDENCE.csv** header exactly `item,value`, each item exactly once: `noncoauthor_merged_prs` (integer), `findings_reported` (integer), `findings_contained_2_days` (integer ≤ reported), `findings_reached_outside_pilot` (integer ≤ reported), `sponsor_accepted` (`yes`/`no`).

## Criteria (PLAYBOOK §9 Phase 1 step 9)
1. **Weekly use**: among the last 3 weeks present (highest week numbers), at least 2 weeks have `used_yes / sent ≥ 30%` **and** `responses / sent ≥ 50%` **and** `responses ≥ 5`. A week with fewer than 5 responses is shown as "fewer than 5 responses: not reported" and cannot count. Fewer than 3 weeks present → criterion INSUFFICIENT.
2. **Outside contributions**: `noncoauthor_merged_prs ≥ 3`.
3. **Measured savings**: tasks with token verdict PASS and net weekly saving POSITIVE (from `measure` on the given files) ≥ 4.
4. **Findings contained**: `findings_contained_2_days == findings_reported` and `findings_reached_outside_pilot == 0`. Zero findings passes. Findings are counted, never penalised.
5. **Sponsor**: `sponsor_accepted == yes`.

**GO** iff all five PASS. Otherwise **NO-GO** with each failing criterion named, followed by the playbook rule: "rerun weeks 1–4 once with the fixes; a second miss means stop and share the results internally." INSUFFICIENT on any criterion → NO-GO (not enough data).

## Output
One line per criterion: PASS / FAIL / INSUFFICIENT with the numbers (percentages to one decimal, exact counts), the per-week pulse table (suppressed weeks shown as such), the overall verdict and the rerun rule. Deterministic; LF; exit 0 for GO and NO-GO alike.

## Acceptance
Directed tests per criterion (pass, fail, boundary at exactly 30% / 50% / 5 responses / 3 PRs / 4 tasks), week selection (last 3 by number, out-of-order rows), suppression of < 5, INSUFFICIENT paths, evidence file grammar and duplicates, measure reuse (template files give 1 task → criterion 3 FAIL), error paths with sentinel test, golden output for a template set in `templates/stopgo/`, subprocess exit codes. Exact arithmetic (Fraction) for ratios.

## Rev 2 amendments (round 1)
1. **Window = weeks W−2..W** where W is the highest week present; a week absent from the window counts as not met and prints "no row". (R1-01)
2. **Overall verdicts GO / NO-GO / NOT READY.** W < 4 → NOT READY (exit 0, no rerun sentence). Only criterion 1 can be INSUFFICIENT; NOT READY replaces INSUFFICIENT→NO-GO. (R1-02)
3. **Privacy**: per-week output is "met" / "not met" / "fewer than 5 responses" / "no row" only; counts and percentages per week print only with `--counts` (for the form owner). A suppressed week never shows sent, responses or used. PULSE.csv is kept by the form owner and never committed (templates use synthetic numbers). Residual risk — a unanimous week reveals every member's answer to anyone who sees counts — is a **Confirm** with the privacy contact. (R1-03)
4. **Criterion 3 counts distinct skills** (overhead `skill` column) among tasks with verdict PASS and net weekly saving POSITIVE, reusing `analyse()`; a task without an overhead row is not positive; NO TOKEN CLAIM tasks never count. (R1-04)
5. **Clarification**: the 50% response rate applies per qualifying week (stricter reading of PLAYBOOK §9 Phase 1 step 9). The `responses ≥ 5` gate means a week that cannot be reported cannot count. Per-week denominators handle a changing `sent`. (R1-05)
6. **Weeks 1–4 only**; a rerun uses a fresh file. (R1-06)
7. Footer: "evidence as entered by the champion; not checked". EVIDENCE.csv is committed by a PR reviewed by another co-author. The tool never derives PR counts from Git. (R1-07)

## Rev 3 amendments (rounds 2 and 3, reviewed in one pass) — FROZEN
1. `week` ∈ 1–4 (else exit 2), unique. W < 4 → **NOT READY** (criteria 2–5 still printed, no rerun sentence). W = 4 → window is weeks 2, 3, 4. INSUFFICIENT is removed. (R2-01)
2. **Default output**: criterion 1 prints only "N of 3 weeks met" plus a per-week line "met" / "not met" / "fewer than 5 responses" / "no row". `--counts` adds per-week sent, responses, used and percentages under the header "team totals: pilot channel only". A suppressed week shows no numbers in either mode. (R2-02, R3-04)
3. Golden outputs for GO, NO-GO and NOT READY; five NO-GO variants each failing exactly one criterion. (R2-03)
4. Boundary and window vectors exactly as listed in review R2-04; float mutants are not claimed to be killed. (R2-04)
5. Criterion 3: a skill counts if **at least one** of its tasks has PASS and net POSITIVE (measure reports every task, so retried tasks stay visible to the reviewer). Vectors: 5 tasks over 4 skills → PASS; 4 over 3 → FAIL; net exactly 0, missing overhead row, and NO TOKEN CLAIM never count. (R2-05)
6. EVIDENCE grammar: items as specified, each once (second occurrence → "listed twice" at that line); unknown item → error, never echoed; missing item → line 0, field `file`, naming the item; integers via the measure grammar; `sponsor_accepted` exactly `yes` or `no` ("must be yes or no (lowercase)"); cross-field checks (contained ≤ reported, outside ≤ reported) after all rows. **File check order**: PULSE, EVIDENCE, PAIRS, PRICES, no-price-row, OVERHEAD. (R2-06, R3-05)
7. PULSE.csv lives outside the repo (or as an ignored file): `.gitignore` gains `pulse.csv` and `measurements/pulse.csv`. The PULSE.csv header is the F19→F21 contract: the form owner types one row per week by hand from the form's totals; F21 has no aggregator. (R3-01, R3-02)
8. Verdict line first, then criteria, then footers. (R3-03)
9. **Confirm**: whether PRs and findings accumulate across the rerun (owner decision). (R3-06)

## Test defects found while building (not product defects)
T-01 window tests read the verdict line instead of the criterion line; T-02 duplicate-item test expected line 6 instead of 7.
