# Incidents: when a skill causes a problem

Anyone may report. Findings are counted, never penalised: a reported problem is the system working.

## Report
- **While this repo is public, do not open an issue for a data, secret or unsafe-instruction finding.** Message the security contact and a co-author directly. Open the issue only after containment, titled `incident: <skill-name>`.
- For wrong or harmful output with nothing sensitive, open an issue with the **Incident** template (label `incident`) right away.
- Name the file and line only. Never paste output, prompts, screenshots or the sensitive content anywhere.

## Who is on point
The first co-author to comment or reply `taking this` owns the incident. If no co-author has done so by the end of the next working day, the security contact owns it.

## Confirm, then count
A co-author or the security contact writes `confirmed` or `not a finding`. Only confirmed findings count. The clocks below start at the **first report**, not at confirmation.

## Timeline
| When | Who | What |
|---|---|---|
| Same day | Reporter, security contact | Data or secret findings reach the security contact |
| Within 1 working day | On-point co-author | Confirms or rejects; if confirmed, tells pilot members to uninstall the skill (name only, no reason for data or secret findings) |
| Within 2 working days | On-point co-author, Cursor admin | **Contained** = the skill is gone from this repo and from the team marketplace, and members have been told to uninstall it. Removal from machines is tracked separately. |

## Revoke a skill
1. Search `skills/` for the skill's name; anything that references it is revoked or fixed in the same pull request.
2. Open a pull request that removes `skills/<name>/` and `registry/<name>.yaml`; any co-author or the security contact may approve and merge it the same day.
3. Run `python scripts/skillbook.py catalog` and commit the updated CATALOG.md in the same pull request.
4. Ask the **Cursor admin** to remove or block the skill in the team marketplace and to report when installed copies are gone (**Confirm** how fast removal reaches machines; CURSOR_QUESTIONS D4).
5. If the skill was published straight from Cursor's UI (not through this repo), ask the Cursor admin to unpublish it.

`revoked.txt`, release tags and `install` from the playbook do not apply to Cursor installs (ADR-004); step 4 replaces them.

## Data or secret found
1. The security contact decides the response; the content is never quoted in issues, chat or commits.
2. The credential's owner rotates any exposed credential immediately; the security contact confirms it was done.
3. Ask the Git host admin (**Confirm** who; PLAYBOOK §3 row 10) to purge the content from history, forks and caches, and record in the issue that the purge was done (not what was purged).

## Close out
- Post-incident note in the issue: what got through, which control failed (lint, reviewer checklist, capability rule), and the checklist or rule change made.
- Count it for the stop/go evidence file:
  - `findings_reported` — confirmed findings;
  - `findings_contained_2_days` — those contained within 2 working days of the first report;
  - `findings_reached_outside_pilot` — those that reached anyone outside the pilot.
