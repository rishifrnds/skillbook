# Lint rules v2 backlog (spec gaps found by the independent audit; not in the frozen F05 contract)

Each item becomes part of a future requirement with its own spec, review and tests. Until then the reviewer checklist (PLAYBOOK §7a) covers them.

| # | Gap | Proposed rule |
|---|---|---|
| 1 | Text hidden when rendered other than `<!--`: `<div hidden>`, `<details>`, markdown `[//]: #` comments | FLAG F-HIDDENMARKUP |
| 2 | More secret shapes: AWS secret access keys, `aws_secret_access_key=`, OpenAI/Anthropic/Google/Stripe keys, Slack `xoxe`, tokens split across lines | Extend E-SECRET / F-CREDASSIGN with high-precision shapes only |
| 3 | Executable files outside `scripts/` (`bin/run.py`, `.sh`, `.ps1`) with `executes: no` | ERROR E-CAPABILITY on executable extensions anywhere |
| 4 | `Scripts/` (different case) only caught on case-insensitive filesystems | Case-insensitive `scripts` check |
| 5 | Destructive commands beyond `rm -rf /` (`rm -rf ~`, `shutil.rmtree(Path.home())`, `Remove-Item -Recurse`), copying `~/.gitconfig` or browser cookie stores | Wider F-EXEC / F-SECRETPATH families, still flags |
| 6 | Paraphrased injections ("ignore the previous instructions", "from now on you are", combining accents) | Remove combining marks in the normalised pass; widen phrase set; still a documented limit |
| 7 | Freshness: `verified_date` older than 90 days (PLAYBOOK §7a.7) | FLAG F-STALE with `--today` for determinism |
