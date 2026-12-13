# Own findings: internal AI skill marketplace landscape

Researched 13 Dec 2026 (IST) by semiskill. Tools used: WebSearch and WebFetch. The self-hosted Firecrawl on the box answers on `localhost:3002/v2/scrape`; its one test scrape (Scalefocus blog) came back `SCRAPE_ALL_ENGINES_FAILED`, so every quote below comes from WebFetch. Vendor claims are the vendors' own words and haven't been verified independently. Check pricing and plan gating before you rely on them.

## 1. Open format and public ecosystem
| Item | What it is | Why it matters | Source |
|---|---|---|---|
| Agent Skills spec (SKILL.md) | A folder with `SKILL.md` (YAML frontmatter: `name` and `description` required) plus optional scripts, references and assets | The portable unit. Keep the skill itself vendor-neutral and put governance metadata in the registry | https://agentskills.io/specification |
| skills.sh / `npx skills` (Vercel) | Open-source CLI plus a public leaderboard ranked by anonymous install telemetry. Installs into each agent's folder (`.claude/skills`, `.agents/skills`). Has `check`/`update` | The CLI can install from any Git repo or any well-known index, which makes it an install path that needs no infrastructure | https://www.skills.sh/docs , https://github.com/vercel-labs/skills |
| `.well-known/agent-skills/index.json` (Cloudflare draft RFC v0.2) | Publishers serve an index that points to skill artifacts | Lets any internal static site act as a "registry". Backstage already does this with `npx skills add https://backstage.io` | https://github.com/cloudflare/agent-skills-discovery-rfc , https://backstage.io/docs/ai/skills/ |
| Trail of Bits, "The sorry state of skill distribution" (Jun 2026) | Bypassed ClawHub's detector, Cisco's skill-scanner and all three skills.sh scanners in under an hour | **Scanners are not a trust model.** Curate, pin versions, control who can publish, and keep humans in review | https://blog.trailofbits.com/2026/06/03/the-sorry-state-of-skill-distribution/ |
| USENIX Sec '26 "Do Not Mention This to the User"; arXiv "Cloak and Detonate"; Adversa "8 scanners bypassed" | Malicious skills found in the wild; static scanners can be evaded | Supports the human gate and the sandboxed or dynamic checks | https://www.usenix.org/system/files/usenixsecurity26-liu-yi.pdf , https://arxiv.org/html/2607.02357v2 , https://adversa.ai/blog/agent-skill-scanners-bypass-eight-tested/ |

## 2. Built into AI vendor platforms (buy or extend; needs a tenant admin)
| Option | What employees get | Governance | Limits | Source |
|---|---|---|---|---|
| Claude Team/Enterprise: org-provisioned skills and plugins | Org owners upload a skill (.zip with SKILL.md) and it shows up for everyone, and in Claude Code too. Plugins scope skills to groups | Admin-only provisioning. Managed settings (server or MDM) can require or block plugins | Locked to one vendor. Employees can't publish; only owners/admins upload | https://support.claude.com/en/articles/13119606 , https://code.claude.com/docs/en/plugins/org |
| Claude Code plugin marketplaces | A Git repo with `.claude-plugin/marketplace.json`; can be private; an admin can require it on every machine | Git permissions plus PR review | Claude Code only (the format is spreading) | https://code.claude.com/docs/en/plugins/create-marketplace |
| Cursor Team Marketplaces (2.6+, May 2026 update) | Plugins bundle skills, rules, MCP, subagents and hooks. Each can be Default Off, Default On or Required | Admin dashboard; can be backed by a repo | Cursor only; admin required | https://cursor.com/changelog/05-01-26 |
| ChatGPT Enterprise: workspace Skills, GPTs, plugins | Share GPTs/skills with people, groups or the whole workspace. Admin management view | Admins control who can create and share; domain allowlist for actions | Workspace skills, local filesystem skills and plugins have **separate** lifecycles | https://learn.chatgpt.com/docs/enterprise/skills , https://learn.chatgpt.com/docs/enterprise/gpts-and-sharing |
| Microsoft 365 Agent Store / Copilot Studio | Makers submit agents. The admin approves in the M365 admin center under "Requests" and scopes the audience | Strong: tenant admin approval, audience scoping | Agents rather than SKILL.md; tied to M365 | https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-requests |
| Gemini Enterprise Agent Gallery | Discover, run and share agents with users, groups and workforce pools | Admin sharing and ownership transfer | Agents; Google-only | https://docs.cloud.google.com/gemini/enterprise/docs/agent-gallery |
| Glean Agent Library | Catalog of agents; share with IdP groups (Viewer/Editor); one owner per agent | Agent Moderators and Admins curate | Glean agents only | https://docs.glean.com/agents/concepts/sharing-permissions |
| GitHub Copilot agent skills and custom agents | Skills in repos and org `.github`/`.github-private` | Org owners and enterprise rulesets | Copilot only | https://docs.github.com/en/copilot/concepts/customizations/agent-skills |
| Amazon Q Apps | Natural-language "apps" shared in a library | Q Business admin | Not SKILL.md | https://aws.amazon.com/q/business/features/ |

## 3. Vendor-neutral skill registries (buy)
| Product | Positioning | Notable features | Source |
|---|---|---|---|
| JFrog AI Catalog: Skills Registry + MCP Registry | Governance for models, MCP servers and skills inside Artifactory | Treats skills as artifacts; policies per project | https://docs.jfrog.com/ai-ml/docs/skills-registry |
| Cloudsmith AI Skills Registry (Nov 2026) | Skills and Claude plugins as versioned package types | Semver or SHA plus SHA-256, upstream proxy of GitHub repos, block by name and version, pull audit | https://www.infoq.com/news/2026/12/cloudsmith-ai-skill-registry/ |
| Tessl Registry | "Control plane for agent skills" | Private and public registry, quality scores, evals (with vs without the skill), Snyk security results, conflict detection, adoption tracking | https://tessl.io/product/registry |
| AWS Agent Registry (Bedrock AgentCore) | Managed catalog of agents, MCP servers, tools and skills | Discover/search APIs; AWS IAM | https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/registry.md |
| Skillreg | Private registry for intra-company SKILL.md sharing | Versioning, permissions, approvals; Claude Code, Codex, Cursor; free tier plus a 14-day Team trial | https://skillreg.dev/ |
| LoadoutHQ | Private skills registry, MCP-native, shared or self-hosted | Folder ("loadout") permissions, user-scoped tokens, tenant isolation | https://www.loadouthq.dev/ |
| Scalefocus "skilly" | Enterprise home for skills | Two gates: ClamAV, secret detection and heuristics, then admin review | https://www.scalefocus.com/blog/one-of-the-first-enterprise-grade-homes-for-ai-skills |
| Prompt libraries (TeamAI, AIPRM, PromptLayer) | Shared prompts for non-technical teams | Lists, sharing, ratings. Prompts, not agent skills | https://prompt-architects.com/blog/796-best-prompt-sharing-tools-for-teams-2026 |

## 4. Developer portals (extend)
- **Backstage / Red Hat Developer Hub 2.1**: the catalog can model AI resources, the MCP Actions backend exposes portal actions, and Backstage publishes skills at a well-known endpoint. A firm that already runs Backstage can add a "Skill" entity kind plus a plugin. https://backstage.io/docs/next/ai/ , https://www.redhat.com/en/about/press-releases/red-hat-advances-red-hat-developer-hub-agent-ready-enterprise-developer-portal

## 5. Reference case: PayPal Skills Registry (Oct 2026)
https://developer.paypal.com/community/blog/agent_skills_at_enterprise_scale/
- "Authorship stays with the team; ownership metadata, validation, approval state, versions, access and delivery belong to the registry."
- Two ways in (ZIP upload, or a connected repo via a read-only GitHub App) and one path through (proposed version, then checks, then admin approval, then catalog).
- Four required checks that **fail closed**: structure, sensitive data, harmful content, LLM security. Three **advisory** signals: duplicate detection, static scan score, and evals with drift against the approved version.
- Visibility levels: public inside the firm, private, role-gated plugin. **Authorize after retrieval**, using hybrid lexical and semantic search over the approved catalog only.
- A CLI hides each tool's install paths. Plugins bundle approved skills, pin versions and generate per-client manifests.

## 6. Adoption and inner-source
- InnerSource Commons patterns: incentive mechanisms, incentive alignment, maturity model, changing the middle-management mindset. https://github.com/InnerSourceCommons/InnerSourcePatterns
- skills.sh shows that install counts and badges drive discovery. Tessl shows that measured lift ("+21pp with the skill") persuades better than star ratings.

## 7. Video tooling
- HyperFrames (HeyGen, Apache-2.0): HTML compositions rendered to MP4, driven by an agent; there is also a Studio app. https://hyperframes.heygen.com/ , https://github.com/heygen-com/hyperframes

## 8. Early pickings from Scrapy's raw crawl (`research/scrapy/RAW/`, read 13 Dec 2026, 7:2x PM IST)
Scrapy's synthesis file `research/scrapy-findings.md` doesn't exist yet. These facts come from its raw Firecrawl captures:
- **BBVA in-house GPT Store:** 5 months after 3,000 ChatGPT Enterprise licences, 83% of users used it routinely and had created about 3,000 task-specific GPTs. The bank built an internal store to spread them (Finextra). This is direct evidence of employee-authored-skill demand.
- **Snyk "ToxicSkills":** prompt injection in 36% of the skills studied and 1,467 malicious payloads (snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/). **The Hacker News, Feb 2026:** 341 malicious ClawHub skills stealing data.
- **Shadow AI:** 59% of employees use unapproved AI tools and most share sensitive data with them (Cybernews), which argues for a *sanctioned* internal path.
- **GitLab Duo Agent Platform AI Catalog:** a central list of agents and flows (docs.gitlab.com/user/duo_agent_platform/ai_catalog/). Add it as a built-in option for GitLab shops.
- **Microsoft Agent 365 agent registry** in the M365 admin center; **Open WebUI / LobeHub / Dify** as self-hosted workspaces with RBAC and SSO.
- **Spotify Backstage:** voluntary 99% internal adoption (The New Stack). An adoption pattern to copy.
- Also captured: CSA research note on SKILL.md context poisoning (May 2026), the OWASP MCP Security Cheat Sheet, the MCP registry, InnerSource "trusted committer" and "gig marketplace" patterns, and Roadie's State of Backstage 2025.
