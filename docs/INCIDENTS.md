# Incidents: when a skill causes a problem

Anyone may report. Findings are counted, never penalised: a reported problem is the system working.

## Report
- Open an issue with the **Incident** template (label `incident`). Title it `incident: <skill-name>`; put no sensitive detail in the title or body.
- If it involves data or secrets, also tell the **security contact** directly, the same day. Never repost the content anywhere.

## Timeline
| When | Who | What |
|---|---|---|
| Same day | Reporter, security contact | Data or secret findings reach the security contact |
| Within 1 working day | A co-author | Acts on the issue: confirms, revokes if needed |
| Within 2 working days | Co-author, Cursor admin | Contained: the skill can no longer be installed and installed copies are being removed |

## Revoke a skill
1. Open a pull request that removes `skills/<name>/` and `registry/<name>.yaml`; any co-author or the security contact may approve and merge it the same day.
2. Run `python scripts/skillbook.py catalog` and commit the updated CATALOG.md in the same pull request.
3. Ask the **Cursor admin** to remove or block the skill in the team marketplace and to confirm when installed copies are gone (**Confirm** how fast removal reaches machines; CURSOR_QUESTIONS D4).
4. Tell pilot members in the pilot channel to uninstall it from Cursor now.
5. If the skill was published straight from Cursor's UI (not through this repo), ask the Cursor admin to unpublish it.

## Data or secret found
1. The security contact decides the response; the content is never quoted in issues, chat or commits.
2. Rotate any exposed credential immediately.
3. Ask the Git host admin (**Confirm** who) to purge the content from history, forks and caches, and record in the issue that the purge was done (not what was purged).

## Close out
- Post-incident note in the issue: what got through, which control failed (lint, reviewer checklist, capability rule), and the checklist or rule change made.
- Count it for the stop/go evidence file:
  - `findings_reported` — every incident with a confirmed finding;
  - `findings_contained_2_days` — those contained within 2 working days;
  - `findings_reached_outside_pilot` — those that reached anyone outside the pilot.
