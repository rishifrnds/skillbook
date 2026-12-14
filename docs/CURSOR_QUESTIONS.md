# Questions for Synopsys's Cursor admins

*13 Dec 2026; draft answers added 14 Dec 2026. Purpose: confirm end to end whether Synopsys employees can publish, install, update and give feedback on AI skills through Cursor's team marketplace, before anything is built. Background: `docs/CURSOR_FEASIBILITY.md`. Fill in the Answer column and send this file back; "don't know" is a useful answer too.*

**Draft answers** (14 Dec) came from an assistant on the Synopsys network that read Cursor's public docs and this machine's Cursor setup, without testing in the UI. Tags: *Local* = observed on that machine; *Docs* = how Cursor works in general, not confirmed for Synopsys; *Unknown* = only Synopsys can answer. Internal identifiers (team ID, internal plugin names) are deliberately left out of this repo. Admin replies overwrite these.

**Must-have** questions decide whether the plan works at all. **Nice-to-have** ones shape the design.

## A. Plan and organisation (must-have)
| # | Question | Answer |
|---|---|---|
| A1 | Which Cursor plan does Synopsys use: Teams or Enterprise? | Unknown. Audit log tab in the dashboard would indicate Enterprise. |
| A2 | Is there one Cursor team for the whole company, or several (per BU, site or group)? Roughly how many? | Probably one (Local: sign-in pinned to a single team ID by central policy). Other teams elsewhere unknown. |
| A3 | Who are the Cursor admins, and how do employees request an admin change? | Unknown (Dashboard → Members lists admins). |
| A4 | Roughly how many employees have a Cursor seat? | Unknown. |
| A5 | Which Cursor version is rolled out? Are team marketplaces (Cursor 2.6+) available to us? | Yes (Local: Cursor 3.32.4; a Default team marketplace is in use). |

## B. Team marketplace settings (must-have)
| # | Question | Answer |
|---|---|---|
| B1 | Is a team marketplace set up today? If yes, what is in it? | Yes (Local: Default marketplace holds two internal MCP-server plugins, admin-added). |
| B2 | Is "Allow Members to Publish" (or the equivalent setting) on or off? Who decides? | Probably on (Docs default); who decides unknown. |
| B3 | Can a non-admin employee publish a skill from Customize → Skills → Publish? Please try with a harmless test skill. | Likely yes (Docs); **not tested**. |
| B4 | Who can see a published skill: the whole Cursor team, or only certain groups? Are Team Access groups or distribution groups in use? | Whole team by default; admins can limit to groups synced by SCIM (Docs). Synopsys use unknown. |
| B5 | Can a skill be installed by default or made Required for a group? (Enterprise only, per Cursor's forum.) | Yes: Default Off / Default On / Required per plugin (Docs); Required likely Enterprise. Member skills start opt-in. |
| B6 | If there are several Cursor teams, can a skill published in one be seen in another? Is there any company-wide marketplace? | No cross-team marketplace (Docs). Moot if one team. |
| B7 | Where are Cursor's personal and project skills folders on Windows and macOS, and what are the menu path and labels to install, update and uninstall a team-marketplace skill? | |

## C. Our own Git repo as the marketplace (must-have)
| # | Question | Answer |
|---|---|---|
| C1 | Can an admin import a GitHub repo as a team marketplace? Does our Git host work (GitHub.com, GitHub Enterprise Cloud, or on-prem GitHub Enterprise Server)? | Admin import from GitHub, GitLab, Bitbucket, Azure DevOps (Docs). **On-prem GitHub Enterprise Server not documented; reachability from Cursor cloud doubtful. Highest risk.** |
| C2 | Is the Cursor GitHub App allowed on our GitHub org (needed for auto-refresh)? | Only for auto-refresh; manual Refresh otherwise (Docs). Synopsys policy unknown. |
| C3 | If the repo is the marketplace, can we require pull-request review before a skill appears (branch protection on main)? | Yes, via Git host branch protection on the tracked branch. |
| C4 | Can a project owner (not an IT admin) create such a repo and set branch protection? | Partly: project owner creates repo and protection; an admin must import (Docs). |

## D. Publishing, updates and removal (must-have)
| # | Question | Answer |
|---|---|---|
| D1 | When a member publishes a skill, where is it stored (a Cursor-hosted repo or ours)? Can admins see or export that copy? | Cursor-hosted repo for the team (Docs). Export not documented. |
| D2 | When the author edits and republishes, do teammates get the new version automatically, or must they refresh or reinstall? | Author runs "Sync changes" (Docs); timing for installers unknown. **Test.** |
| D3 | Is there any review or approval step before a member-published skill becomes visible? | None documented; only gate is turning member publishing off. |
| D4 | How does an admin remove or block a skill that is already installed on people's machines? How fast does it take effect? | Author can unpublish; admin can remove or change mode (Docs). Speed to installed machines undocumented. |
| D5 | Does the admin dashboard show who published each skill and when? Is there an audit log? | Audit log is Enterprise-only; no skill-publish event seen (Docs). Ask Cursor. |

## E. Feedback and usage data (must-have for the shared catalog)
| # | Question | Answer |
|---|---|---|
| E1 | Does the team marketplace have ratings, reviews, comments or "works for me" in any form? | No (Docs). |
| E2 | Can admins see install counts or how often each skill is used? | Probably not per skill; Admin API has per-user usage events (Docs). |
| E3 | Is there an Admin API (or export) to list all skills in the marketplace with owner, description and date? | Not documented. |
| E4 | Can admins see token usage per user, per team or per request in the Cursor dashboard? Is it exportable? | Yes: Admin API filtered usage events give per-request input/output/cache tokens; needs admin key (Docs). Usage export unconfirmed. |
| E5 | Can an individual see the token count of their own requests (needed to measure a skill's token saving)? | Probably, via personal usage view (Docs, medium confidence). **Verify.** |

## F. Policy and data (must-have; may need IT, security or legal)
| # | Question | Answer |
|---|---|---|
| F1 | Which data may be used in Cursor at Synopsys (code, internal docs, customer data, design data)? Is privacy mode enforced? | Unknown. Privacy Mode can be enforced team-wide (Docs). |
| F2 | Are there written rules for what an internal skill may contain (customer names, design data, export-controlled content, licensed docs)? Who owns those rules? | Unknown. |
| F3 | Is there already an internal AI program, prompt library or skill catalog we should join instead of starting a new one? Who owns it? | Unknown. Internal MCP plugins in the marketplace suggest an existing curator: find them first. |
| F4 | Who should review skills for security or data issues before they are shared? | Unknown. Suggestion: security + repo owner via PR review. |
| F5 | Are skills that include scripts allowed? Any restrictions (no network, no installs)? | Unknown. Cursor allows scripts; local sandbox policy exists (Local). |
| F6 | Can we host a shared catalog page on the internal Git host (e.g. GitHub Pages or README) visible to all Cursor users? | Likely yes; IT question. |

## H. Catalog (added 14 Dec)
| # | Question | Answer |
|---|---|---|
| H1 | Which Git host type holds the skills repo: GitHub.com, GitHub Enterprise Server, GitLab or other? The catalog's feedback links work only on GitHub forms. | |
| H2 | Does the host honour `.github/ISSUE_TEMPLATE/` and can the `skill-feedback` label be created? | |
| H3 | In rendered repo files on the company host, do `$...$` (math), `GH-12`, commit SHAs or custom references (e.g. ticket keys) become links or change appearance? | |

## G. Nice-to-have
| # | Question | Answer |
|---|---|---|
| G1 | Are other AI tools approved too (Claude, Copilot, others)? Should skills also work there? | Unknown. Skills use the open Agent Skills format, so portable. |
| G2 | Which models are available in Cursor at Synopsys, and are there per-user limits or budgets? | Many models; admins can restrict models and set per-user spend limits (Docs). Synopsys limits unknown. |
| G3 | Is there an internal channel or community for Cursor users we can announce in? | Unknown. |
| G4 | Would the Cursor admins sponsor or co-own a pilot with one team? | Unknown. |
| G5 | Anything planned (Cursor features or internal policy) in the next 3–6 months that affects this? | Unknown. Cursor menu names change between doc pages; check labels when testing. |

## What happens with the answers
- **A, B, D all yes** → the team marketplace is the install path (ADR-004 accepted).
- **C yes** → reviewed mode: the marketplace is our GitHub repo, and skills arrive by pull request.
- **E mostly no** (expected) → we build the shared catalog with ratings and reviews on the company Git host.
- **F** sets the content rules (playbook §3 lanes) and who reviews.
- Any must-have "no" → we revise the plan before building.
