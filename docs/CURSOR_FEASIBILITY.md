# Can Synopsys run skillbook on Cursor's team marketplace?

*13 Dec 2026. Desk check only: nothing below was tried in a real Cursor account. Status per claim: **Documented** (Cursor docs as quoted in search results), **Forum** (Cursor staff or users on forum.cursor.com, Mar–Jun 2026), **Not documented**.*

## Short answer
Probably yes for publishing and installing, no for ratings and reviews, and unknown for Synopsys itself until someone checks the account. Cursor's docs say any member of a Teams or Enterprise plan can publish a skill to the team marketplace by default. Nothing documents ratings, reviews, install counts or usage analytics, so those must come from our own shared catalog.

One warning about the evidence: on 13 Dec 2026, cursor.com's documentation URLs (`/docs/plugins.md`, `/help/customization/plugins`, `/help/customization/skills`) returned a permanent redirect to `docs.grok.com`. We did not follow it. So the publish details below come from search-result excerpts of Cursor's docs and from the forum, not from a page we read in full. That is why the hands-on check below matters.

## What the sources say

| Question | Answer | Status |
|---|---|---|
| Which plans have team marketplaces? | Teams: 1. Enterprise: unlimited. | Documented + Forum |
| Can any member publish a skill? | Yes by default: Customize → Skills → open a personal skill → Publish. Cursor packs it as a plugin, stores it in a repo Cursor hosts for the team, and adds it to the Default marketplace. | Documented (excerpt) |
| Can admins stop that? | Yes: "Allow Members to Publish" on the Default marketplace; off = admins only. One mirror names a different setting ("Allow Local Plugin Imports"), so the exact name may vary. | Documented (excerpt) |
| Review or approval before teammates see it? | None described for the team marketplace. (Cursor's *public* marketplace reviews every plugin; that is a different thing.) | Not documented |
| Can the marketplace be our own Git repo? | Yes: admins import a GitHub repo of plugins (Dashboard → Settings → Plugins → Import). GitHub only; GitLab not yet. GitHub Enterprise "should be supported", but one user hit an error with on-prem GHE. Auto-refresh needs the Cursor GitHub App on the repo's org. | Forum |
| How do teammates get skills? | Opt-in: they find it in the marketplace and install it. Enterprise can mark plugins Required for a distribution group. Team Access groups control who sees what. | Documented + Forum |
| Updates | Push to the repo, then refresh. Users report updates not always reaching installed copies without a manual refresh. | Forum |
| Ratings, reviews, comments, install counts, usage analytics | Nothing found. | Not documented |
| One marketplace across several Cursor teams in a company | Not supported as far as found; "organization-level marketplaces" is an open feature request. | Forum |
| Admin API to list all skills | Not available; it is a feature request. | Forum |
| Use outside Cursor | The skill inside is a plain `SKILL.md`, but it is packaged as a Cursor plugin. | Forum |

## What this means for the plan

1. **Distribution is solved by Cursor.** Our install script, packs and hash checks in PLAYBOOK v0.6 can be dropped for Cursor users.
2. **Publishing straight to the Default marketplace skips review.** That conflicts with PLAYBOOK §7a (instructions are code; customer, export-controlled and licensed content checks). Two ways to run it:
   - **A. Reviewed repo (recommended):** the team marketplace is an imported GitHub repo with branch protection; members contribute by pull request and a co-author reviews with the §7a checklist. "Allow Members to Publish" is turned off, or kept for personal experiments only.
   - **B. Open publish:** members publish directly; a co-author reviews after the fact and removes anything unsafe. Faster, but bad content is visible to the whole team until someone notices.
3. **Ratings, reviews and "check before you build" need our own catalog.** Cursor gives none of this.
4. **Only Cursor users benefit.** Colleagues on other approved tools are out of scope unless we also publish the plain `SKILL.md` folders.
5. **Company-wide reach is limited by Cursor's team structure.** If Synopsys has several Cursor teams, each has its own marketplace (one on Teams, unlimited on Enterprise); there is no org-level one yet.

## The shared skill catalog: where it can live

| Option | Everyone can read | Everyone can rate or review | Fits company policy | Notes |
|---|---|---|---|---|
| Our current control-room artifact (personal claude.ai account) | Only via a public link | **No**: only the owner's organization can write to its database | **Unlikely**: internal skill details would sit on a personal external account | Keep it as the *project* dashboard, without Synopsys skill content |
| A claude.ai artifact owned inside a Synopsys Claude Team/Enterprise org | Yes, inside the org | Yes, for members with interact access | Depends on whether Synopsys has Claude and allows it (**Confirm**) | Only an option if Synopsys already uses Claude |
| Catalog page generated from the marketplace GitHub repo | Yes, for anyone with repo access | Yes: one GitHub issue or discussion per skill, with reactions and comments | Yes: stays on the company's Git host | **Recommended**: no new service, same access as the marketplace |

## Hands-on check (do this first, about 30 minutes, needs a Cursor team admin for steps 1–3)

| # | Check | Pass if | Who |
|---|---|---|---|
| 1 | Which Cursor plan does Synopsys (or your team) have? Dashboard → Settings → billing/plan | Teams or Enterprise | You / admin |
| 2 | Dashboard → Settings → Plugins: is there a Team Marketplace section, and what are its settings? | Section exists; note the exact setting names | Admin |
| 3 | Is "Allow Members to Publish" (or similar) on? | Setting visible; record its value | Admin |
| 4 | As a non-admin, Customize → Skills → open a personal test skill → Publish | Skill appears in the team marketplace | You |
| 5 | A teammate on the same team installs it | Install works; skill triggers in their chat | A teammate |
| 6 | Edit the skill and republish; teammate refreshes | Teammate gets the new version | You + teammate |
| 7 | Can the admin import a GitHub (or GitHub Enterprise) repo as a marketplace? | Import succeeds | Admin |
| 8 | Look for any rating, review, comment or install-count field | Record "none" or what exists | You |
| 9 | Does the admin dashboard list who published what? | Record what it shows | Admin |
| 10 | Is Cursor approved for the data your skills would touch? | Written answer | IT / AI enablement |

Use a harmless test skill for steps 4–6 (for example, "turn meeting notes into an action list"). No customer, design or internal-system content.

## Sources
- Cursor docs search excerpts: https://cursor.com/docs/plugins , https://cursor.com/help/customization/plugins , https://prod.cursor.com/help/customization/skills (redirected on 13 Dec 2026; not read in full)
- Cursor 2.6 Team Marketplaces announcement and replies: https://forum.cursor.com/t/cursor-2-6-team-marketplaces-for-plugins/153484
- Company-managed skills thread: https://forum.cursor.com/t/company-managed-skills/162881
- Third-party summaries, lower authority: https://tryglen.com/blog/share-agent-skills-with-your-team , https://agentskillsmarketplace.dev/team-skills-registry/

## Readiness after the draft answers (14 Dec 2026)

Draft answers are in `docs/CURSOR_QUESTIONS.md`. They come from Cursor's docs and one machine's Cursor setup; nothing was tested in the UI.

**Good enough to build and test a small pilot** with harmless Lane A skills (general work practice):
- Cursor 3.32.4 is installed and a Default team marketplace is already in use, so the feature exists for us.
- Member publishing is on by default per the docs, and installs are opt-in.
- Ratings, reviews and per-skill counts don't exist in Cursor, as expected: the shared catalog is ours to build.

**Not good enough yet for:**
- **Reviewed mode (A):** depends on an admin importing our repo, and on-prem GitHub Enterprise Server is not documented as a source (C1).
- **A company-wide launch:** plan tier (A1), audit of who published what (D5), and the data and content rules (F1, F2) are unknown.
- **Token-saving claims:** per-request token visibility for individuals (E5) is unverified; team-level data needs an admin API key (E4).

**Smallest test (one week):**

| Day | Who | What | Answers |
|---|---|---|---|
| 1 | You, 30 min | Publish a harmless test skill from Customize → Skills; confirm it appears in the team marketplace | B3, D3 |
| 1 | A teammate | Install it; check it triggers | B4, B5 |
| 2 | You + teammate | Edit, "Sync changes", see whether the teammate gets the update and how | D2 |
| 2 | You | Unpublish; see whether it disappears for the teammate | D4 |
| 2 | You | Open your own usage view: are per-request tokens shown? | E5 |
| 1–2 | Claude | Skill template, 3 Lane A skills, `skillbook.py lint`, catalog page generator with one issue per skill for ratings | — |
| 3–7 | You + 3–5 colleagues | Publish the 3 skills, colleagues install and use them; run the paired token test on one skill if E5 works | value signal |
| 7 | You | Ask the internal MCP-plugin curator (F3) and an admin about C1, A1, D5 | mode A vs B |

Outcome: mode B (member publishing) proven or not in practice, the token-measurement path known, and the questions for admins narrowed to three.
