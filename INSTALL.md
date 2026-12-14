# Installing skills (Cursor pilot)

Shared skills will reach colleagues through the Cursor **team marketplace**, fed by this reviewed repo (ADR-004, proposed until the hands-on check in docs/CURSOR_FEASIBILITY.md passes). Several Cursor details below have not yet been tried in Synopsys's Cursor; each is marked **Confirm** with its question in docs/CURSOR_QUESTIONS.md.

## Install a shared skill
1. Find the skill in `CATALOG.md` (search the page for your task).
2. In Cursor, open the team marketplace and install the skill (**Confirm** menu path and labels; CURSOR_QUESTIONS B7).
3. Start a new chat and describe your task in your own words. The skill should load when your request matches its description (**Confirm** in Cursor; CURSOR_FEASIBILITY step 5).
4. If the answer does not follow the skill, name the skill in your request. If it still does not load, leave feedback through the skill's link in CATALOG.md (**Confirm** how Cursor shows a loaded skill).

## Update or remove
- Updates arrive after a merged pull request and a marketplace refresh; how and when installed copies update is **Confirm** (CURSOR_QUESTIONS D2).
- To remove a skill, uninstall it in Cursor's marketplace view (**Confirm** labels; CURSOR_QUESTIONS D4). If an incident notice asks you to uninstall, do it now (docs/INCIDENTS.md).
- Install only the skills you use: every installed skill's description is loaded into every session, and a skill that loads for the wrong task costs its whole body. Skills an admin set to Required cannot be removed this way (**Confirm**; CURSOR_QUESTIONS B5).

## Try your own skill before opening a pull request
1. Write it in your branch or fork as described in CONTRIBUTING.md ("Start").
2. Copy your `skills/<name>/` folder into Cursor's personal skills folder on your machine (**Confirm** the folder on Windows and macOS; CURSOR_QUESTIONS B7).
3. Paste `tests/example-input.md` into a new chat and check the answer against `tests/expected.md`.
4. Fill `verified_tool`, `verified_model`, `verified_date` in your registry file, then open a pull request (CONTRIBUTING.md).
5. **Do not use Cursor's Publish button for a skill meant for colleagues.** Published skills skip review and are not listed in the catalog; shared skills go through a pull request.

## Install matrix (PLAYBOOK §5)
Only tools marked verified are in pilot scope. Cursor enters pilot scope when the check in docs/CURSOR_FEASIBILITY.md passes.

| Tool | Supports Agent Skills? | User path | Project path | Shows token usage? | Verified by and date |
|---|---|---|---|---|---|
| Cursor (Teams/Enterprise, team marketplace) | Yes, per Cursor docs (**Confirm** in Synopsys's Cursor) | **Confirm** (B7) | **Confirm** (B7) | **Confirm** (E5: personal usage view; split unknown) | not yet |
| Claude Code, Copilot, ChatGPT, others | — | — | — | — | not in pilot scope (G1) |

## What measuring needs
Measuring a skill needs per-run token numbers from the tool, or the result is NO TOKEN CLAIM; see docs/MEASURE.md.
