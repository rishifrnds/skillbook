# Questions for Synopsys's Cursor admins

*13 Dec 2026. Purpose: confirm end to end whether Synopsys employees can publish, install, update and give feedback on AI skills through Cursor's team marketplace, before anything is built. Background: `docs/CURSOR_FEASIBILITY.md`. Fill in the Answer column and send this file back; "don't know" is a useful answer too.*

**Must-have** questions decide whether the plan works at all. **Nice-to-have** ones shape the design.

## A. Plan and organisation (must-have)
| # | Question | Answer |
|---|---|---|
| A1 | Which Cursor plan does Synopsys use: Teams or Enterprise? | |
| A2 | Is there one Cursor team for the whole company, or several (per BU, site or group)? Roughly how many? | |
| A3 | Who are the Cursor admins, and how do employees request an admin change? | |
| A4 | Roughly how many employees have a Cursor seat? | |
| A5 | Which Cursor version is rolled out? Are team marketplaces (Cursor 2.6+) available to us? | |

## B. Team marketplace settings (must-have)
| # | Question | Answer |
|---|---|---|
| B1 | Is a team marketplace set up today? If yes, what is in it? | |
| B2 | Is "Allow Members to Publish" (or the equivalent setting) on or off? Who decides? | |
| B3 | Can a non-admin employee publish a skill from Customize → Skills → Publish? Please try with a harmless test skill. | |
| B4 | Who can see a published skill: the whole Cursor team, or only certain groups? Are Team Access groups or distribution groups in use? | |
| B5 | Can a skill be installed by default or made Required for a group? (Enterprise only, per Cursor's forum.) | |
| B6 | If there are several Cursor teams, can a skill published in one be seen in another? Is there any company-wide marketplace? | |

## C. Our own Git repo as the marketplace (must-have)
| # | Question | Answer |
|---|---|---|
| C1 | Can an admin import a GitHub repo as a team marketplace? Does our Git host work (GitHub.com, GitHub Enterprise Cloud, or on-prem GitHub Enterprise Server)? | |
| C2 | Is the Cursor GitHub App allowed on our GitHub org (needed for auto-refresh)? | |
| C3 | If the repo is the marketplace, can we require pull-request review before a skill appears (branch protection on main)? | |
| C4 | Can a project owner (not an IT admin) create such a repo and set branch protection? | |

## D. Publishing, updates and removal (must-have)
| # | Question | Answer |
|---|---|---|
| D1 | When a member publishes a skill, where is it stored (a Cursor-hosted repo or ours)? Can admins see or export that copy? | |
| D2 | When the author edits and republishes, do teammates get the new version automatically, or must they refresh or reinstall? | |
| D3 | Is there any review or approval step before a member-published skill becomes visible? | |
| D4 | How does an admin remove or block a skill that is already installed on people's machines? How fast does it take effect? | |
| D5 | Does the admin dashboard show who published each skill and when? Is there an audit log? | |

## E. Feedback and usage data (must-have for the shared catalog)
| # | Question | Answer |
|---|---|---|
| E1 | Does the team marketplace have ratings, reviews, comments or "works for me" in any form? | |
| E2 | Can admins see install counts or how often each skill is used? | |
| E3 | Is there an Admin API (or export) to list all skills in the marketplace with owner, description and date? | |
| E4 | Can admins see token usage per user, per team or per request in the Cursor dashboard? Is it exportable? | |
| E5 | Can an individual see the token count of their own requests (needed to measure a skill's token saving)? | |

## F. Policy and data (must-have; may need IT, security or legal)
| # | Question | Answer |
|---|---|---|
| F1 | Which data may be used in Cursor at Synopsys (code, internal docs, customer data, design data)? Is privacy mode enforced? | |
| F2 | Are there written rules for what an internal skill may contain (customer names, design data, export-controlled content, licensed docs)? Who owns those rules? | |
| F3 | Is there already an internal AI program, prompt library or skill catalog we should join instead of starting a new one? Who owns it? | |
| F4 | Who should review skills for security or data issues before they are shared? | |
| F5 | Are skills that include scripts allowed? Any restrictions (no network, no installs)? | |
| F6 | Can we host a shared catalog page on the internal Git host (e.g. GitHub Pages or README) visible to all Cursor users? | |

## G. Nice-to-have
| # | Question | Answer |
|---|---|---|
| G1 | Are other AI tools approved too (Claude, Copilot, others)? Should skills also work there? | |
| G2 | Which models are available in Cursor at Synopsys, and are there per-user limits or budgets? | |
| G3 | Is there an internal channel or community for Cursor users we can announce in? | |
| G4 | Would the Cursor admins sponsor or co-own a pilot with one team? | |
| G5 | Anything planned (Cursor features or internal policy) in the next 3–6 months that affects this? | |

## What happens with the answers
- **A, B, D all yes** → the team marketplace is the install path (ADR-004 accepted).
- **C yes** → reviewed mode: the marketplace is our GitHub repo, and skills arrive by pull request.
- **E mostly no** (expected) → we build the shared catalog with ratings and reviews on the company Git host.
- **F** sets the content rules (playbook §3 lanes) and who reviews.
- Any must-have "no" → we revise the plan before building.
