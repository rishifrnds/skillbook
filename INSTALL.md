# Installing skills (Cursor pilot)

Shared skills reach colleagues through the Cursor **team marketplace**, which is fed by this reviewed repo (ADR-004). Several Cursor details below have not yet been tried in Synopsys's Cursor; each is marked **Confirm** with its question in docs/CURSOR_QUESTIONS.md.

## Install a shared skill
1. Find the skill in `CATALOG.md` (search the page for your task).
2. In Cursor, open the team marketplace and install the skill (**Confirm** menu path and labels; CURSOR_QUESTIONS B4, B5).
3. Start a new chat and describe your task in your own words; the skill loads when your request matches its description.

## Update or remove
- Updates arrive after a merged pull request and a marketplace refresh; how and when installed copies update is **Confirm** (CURSOR_QUESTIONS D2).
- To remove a skill, uninstall it in Cursor's marketplace view (**Confirm** labels). If an incident notice asks you to uninstall, do it now (docs/INCIDENTS.md).
- Install only the skills you use: every installed skill's description is loaded into every session and costs tokens.

## Try your own skill before opening a pull request
1. Copy your `skills/<name>/` folder into Cursor's personal skills location on your machine (**Confirm** the path, e.g. a `skills` folder under your Cursor user settings; CURSOR_QUESTIONS B3).
2. Run your worked example (`tests/example-input.md`) and check `tests/expected.md`.
3. Record the tool, model and date in your registry file, then open a pull request (CONTRIBUTING.md).
4. **Do not use Cursor's Publish button for a skill meant for colleagues.** Published skills skip review and are not listed in the catalog; shared skills go through a pull request.

## Install matrix (PLAYBOOK §5)
Only tools marked verified are in pilot scope.

| Tool | Supports Agent Skills? | User path | Project path | Shows token usage? | Verified by and date |
|---|---|---|---|---|---|
| Cursor (Teams/Enterprise, team marketplace) | Yes, per Cursor docs (**Confirm** in Synopsys's Cursor) | **Confirm** (B3) | **Confirm** | **Confirm**: per-request input / output / cache split in the personal usage view (E5) | not yet |
| Claude Code, Copilot, ChatGPT, others | — | — | — | — | not in pilot scope (G1) |

## What measuring needs
`python scripts/skillbook.py measure` needs, for each run, uncached input, output, cache-write and cache-read tokens as separate numbers (docs/MEASURE.md). If Cursor shows only a total or nothing, leave the token cells empty: the result is NO TOKEN CLAIM and only checks and turns are reported. Fill the "Shows token usage?" cell above once this is confirmed.
