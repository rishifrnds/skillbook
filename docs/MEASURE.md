# Measuring a skill's token and time savings

This is the PLAYBOOK §9 Phase 0 step 5 method, run with `python scripts/skillbook.py measure`. It turns 8 paired runs into a verdict a sponsor can read. Copy `templates/measurements/` to `measurements/` to start; the three files there are synthetic examples.

## Before the first run
1. **Pick one recurring task** with a synthetic input you can rerun, and write `tests/expected.md` as checks before any run.
2. **Save your current best prompt** for the task in a text file. That is the baseline, not "no instructions".
3. **Fix the prices first.** Add your model to `measurements/prices.csv` from the vendor's public price page (USD per million tokens) and commit it before the first run. Do not change it during a set.
4. **Check what your tool shows.** You need, per run, uncached input, output, cache-write and cache-read tokens as separate numbers (**Confirm** for each approved tool; see docs/CURSOR_QUESTIONS.md E5). If the tool shows only a total, or nothing, leave all four token cells empty: the result is `NO TOKEN CLAIM` and only checks and turns are reported.

## Running a pair (8 pairs per task)
- Each pair is one run with your saved prompt pasted and one run with the skill. Flip a coin for which goes first; record it in `order` (1 = first).
- Start a new session for every run; same input, same model. If the model changes, restart the whole set.
- A run's tokens are the sum of every request in that run. Do not double count: if your tool includes cached tokens inside "input", subtract them.
- `checks_passed` is the final count against `tests/expected.md`. `human_turns` counts your messages in the run, the first prompt included (1 = it worked first time), up to 5; write 5 if the checks never all passed.

## Filling the files (keep them plain)
- Comma-separated, no quotes, no thousands separators, dates as YYYY-MM-DD. In Excel, format the columns as Text before typing, then save as "CSV UTF-8 (comma delimited)".
- Task ids are short and generic (`notes-to-actions`), never a customer, project or person name.
- `measurements/` holds only numbers. Never paste prompts, outputs, transcripts or anyone else's data. Delete raw usage logs after the result is written. Never take numbers from the admin usage API: that is other people's data.
- In Phase 1, everyone appends rows for their own task to the same three files.

## Running the analysis
```
python scripts/skillbook.py measure measurements/pairs.csv --prices measurements/prices.csv --overhead measurements/overhead.csv
```
- **PASS**: the skill was cheaper in at least 7 of 8 pairs (a tie counts as not cheaper) and passed at least as many checks. 7 of 8 is about 3.5% likely by chance alone.
- **FAIL**, **INSUFFICIENT** (fewer than 8 pairs) and **NO TOKEN CLAIM** are reported too. Report every task you started, including the ones that did not help.
- **Net weekly saving** (with `overhead.csv`) subtracts the skill's own cost: its description is loaded in every session, and it sometimes loads when it is not needed. It is an estimate (input price, once per session, description length ÷ 4).
- The last lines give "token PASS with net POSITIVE: k of m tasks" (needs `overhead.csv`; without it net is not computed and k is 0) (the number the Phase 0 exit and the Phase 1 stop/go use) and the price dates you entered.
