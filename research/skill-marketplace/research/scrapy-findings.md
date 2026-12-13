# Internal Skill Marketplace — Market Research (Scrapy findings)

Prepared for semiskill / Rishi, 13 Dec 2026 (IST). Box run, clean-room, public unauthenticated sources only.
Supporting files: `scrapy/COMPETITORS.csv`, `scrapy/EVIDENCE_LEDGER.csv`, `scrapy/RAW/INDEX.md`, `scrapy/TOOLS_USED.md`.

**Evidence labels:** [V] vendor claim (vendor's own docs/pages) · [O] observed (independent third-party report, research, press, public data) · [F] firsthand (we ran it/measured it on the box) · [I] inference (our analysis) · [U] unknown (not found / not verifiable).
Reddit: not scraped; nothing here comes from Reddit. YouTube: metadata only (RAW/youtube), not used as evidence.

---

## 0. Executive summary (one screen)

1. **The category moved under our feet in late 2026.** Every big AI vendor now ships a *vendor-locked* org skill/agent catalog with admin approval: Claude org skills + plugin library with "Requires review" publishing and security scanning [V]; Cursor Team Marketplaces with Default-On/Required installs and SCIM-group scoping [V]; Microsoft 365 Agent Store "Built by your org" with admin approval [V]; Gemini Enterprise Agent Gallery with optional admin review of sharing [V]; Glean Agent Library with moderators [V]; GitLab AI Catalog with version pinning [V]; Atlassian Rovo [V]. **OpenAI retired custom GPTs** (standard retirement 11 Dec 2026; new GPT creation ended 26 Oct 2026 for affected Enterprise workspaces; migration to plugins) [V] — the biggest "internal GPT store" pattern (BBVA ~3,000 GPTs) [V] is being force-migrated right now.
2. **Skill-specific registries appeared:** Tessl private registry (publishing policies, access controls, adoption tracking, scores/evals/security before install) [V]; JFrog Skills Registry with policy enforcement (preview) [V]; OSS self-hosted: iflytek/SkillHub (5,561★, Apache-2.0) [F], AgenticResourceRegistry (4,162★, Apache-2.0; SAML/SCIM/audit in its feature list) [F/V], saker-ai/skillhub (Git-native versions, RBAC) [V], plus dozens of tiny repos [F].
3. **Security is the wedge, and it's real:** Snyk scanned 3,984 skills (ClawHub + skills.sh): 13.4% had ≥1 critical issue, 36.82% any flaw, 76 confirmed malicious payloads [O]; Koi found 341 malicious ClawHub skills, 335 dropping Atomic Stealer [O]; postmark-mcp npm backdoor BCC'd users' email [O]; Invariant "tool poisoning" and Trail of Bits "line jumping" [O]. skills.sh itself says it "cannot guarantee the quality or security of every skill" [V].
4. **The gap:** nothing is *vendor-neutral + skill-native + governed + feedback-rich* at once. Vendor catalogs lock you to one agent; public hubs (skills.sh, SkillsMP, mcp.so, Glama) have no SSO/approval; prompt tools (PromptLayer, LangSmith, PromptHub, TeamAI) are app-prompt registries, not employee skill catalogs; Backstage is a developer-portal framework without skill semantics. **Ratings/reviews/improvement loops are nearly absent in every enterprise option** [I, from matrix].
5. **Recommended position:** "The neutral, Git-backed, scanned skill catalog for any agent — your skills, your repo, your IdP." MVP = Git-repo-backed catalog + OIDC SSO + review/approval + automated scanning (secrets/injection/scripts) + version pinning/rollback + install CLI that writes to Claude Code / Cursor / Copilot / Codex skill dirs + ratings & "suggest an improvement" PRs + adoption analytics. Pilot as read-only/local-first so a no-admin employee can start without IT.

---

## 1. Competitors and options

### 1.1 Comparison matrix (condensed; full rows with URLs in scrapy/COMPETITORS.csv)

Legend: Y = documented, P = partial, N = not found/absent, ? = unknown.

| Option | Type | Self-host | SSO / SCIM | Governance / approval | Ratings / reviews / feedback | Versioning / rollback | Analytics | Pricing (public) | Vendor-neutral |
|---|---|---|---|---|---|---|---|---|---|
| skills.sh (Vercel) | Public skill directory + `npx skills` CLI | N (CLI is OSS, 43.5k★) | N | N (routine security audits; "cannot guarantee") | Install leaderboard only | Git source | Anonymous install telemetry | Free | Y (many agents) |
| Agent Skills spec (agentskills.io) | Open standard (SKILL.md) | n/a | n/a | allowed-tools (experimental) | n/a | n/a | n/a | Free, Apache-2.0 (28.1k★) | Y |
| Claude org skills + plugin library (Team/Enterprise) | Vendor org catalog | N | ? (not verified this run) | Y: Publishing = Requires review / Open / Off; frozen submitted version; security scanning on Enterprise | N found | Y (later versions re-reviewed) | Compliance API activity feed | Claude plans | N (Claude only) |
| Claude Code plugin marketplaces | Git/URL marketplace.json + managed settings | Y (any Git repo) | via host | Y: enabledPlugins, strictKnownMarketplaces, blockedMarketplaces via MDM/server-managed settings | N | Git | ? | Included | P (Claude Code; Copilot also reads marketplaces per GitHub docs) |
| Cursor Team Marketplaces | Vendor org catalog | N | SCIM groups / org groups | Y: Default On / Required / optional; admin-curated | N | ? | ? | Cursor team plans | N |
| Official MCP Registry | Public metadata registry (preview) | Code is OSS but maintainers say "isn't designed for self-hosting" | GitHub/DNS/HTTP namespace auth | N (leaves curation to aggregators) | N (left to aggregators) | server.json version | N | Free | Y |
| Smithery | MCP registry | N | ? | ? | ? | ? | ? | Proxy/managed identity shut down 31 Oct 2026; stays as public non-proxied registry | Y |
| Glama | MCP registry + inspector + gateway | N | GitHub OAuth for submitters | Automated build/run/audit/score pipeline; schema-drift diffs; malicious → internal review | Scores | Drift versions | ? | ? | Y |
| mcp.so | Public MCP directory | N | N | N | Community stars/rank | N | Rankings | Free | Y |
| ChatGPT Enterprise custom GPTs | Vendor internal GPT store | N | ? SSO not verified; RBAC custom roles Y | Admins limit/disable sharing | N found | N | ? | — | N; **retired 11 Dec 2026 (std)**, migrate to plugins |
| GitHub Copilot Extensions | Was app-based extension marketplace | N | — | — | — | — | — | **Sunset 10 Nov 2025 → MCP** | — |
| GitHub Copilot MCP registry / allowlist | Private registry enforcement | Y (point at your registry URL) | GitHub Enterprise | Y (public preview; managed-settings.json is the GA, "more secure" method) | N | ? | ? | Copilot Business/Ent | P |
| Microsoft 365 Agent Store / Copilot Studio | Vendor org catalog | N | Entra | Y: makers submit, admins approve in M365 admin center; Agent Registry; Power Platform sharing limits | Agent details pane shows "reviews" | ? | Admin analytics (Prompt Gallery) | Copilot Studio $200/pack/mo of 25,000 credits; M365 Copilot $30 | N |
| Microsoft Copilot Prompt Gallery | Shared prompt library | N | Entra | Team prompts | ? | ? | Y (usage & engagement reporting) | with M365 Copilot | N |
| Google Gemini Enterprise Agent Gallery | Vendor org catalog | N | Workforce Identity Federation + SCIM | Default: owners share freely; admins can require review/approval; "Request access" for marketplace agents | ? | ? | ? | Gemini Enterprise plans | N |
| Glean Agent Library | Vendor org catalog | Glean can self-host in private cloud (discounted) | IdP groups | Owner + moderator roles; Agent Creator role; categories curated by admins/moderators | ? | Drafts vs published | ? | Enterprise Flex seats + FlexCredits (rates not public) | N |
| GitLab AI Catalog | Vendor catalog (agents/flows) | Y (self-managed GitLab) | GitLab SSO | Maintainer/Owner roles; managing project controls visibility | ? | Y version pinning | ? | GitLab Duo | P |
| Atlassian Rovo agents | Vendor org catalog | N | Atlassian Access | Studio creation open by default; admins can restrict; warns of "crowded agent directories" | ? | ? | ? | Atlassian plans | N |
| LangSmith Prompt & Context Hub | App prompt/skill registry | Y (Enterprise self-hosted/hybrid) | Enterprise | Owners; environments Staging/Prod | N | Y commits, tags, diff, rollback | Y (observability) | Developer $0; Plus $39/seat/mo; Enterprise custom; LSU $1 | P (LangChain-centric) |
| PromptLayer Prompt Registry | App prompt registry | Y (Enterprise only) | SAML/OIDC via WorkOS + SCIM; audit log; RBAC | Approval flows on protected release labels | N | Y versions + labels | Y | Free $0; Pro $49/mo; Team $500/mo; pay-as-you-go $0.002–0.003/txn | Y |
| PromptHub | Team prompt library | N | ? | Permissions on Team | ? | Y prompt versioning | ? | Pro $9–12/mo; Team $15–20/user/mo (yearly vs monthly) | Y |
| TeamAI | Multi-LLM workspace + shared prompt libraries | N | ? | ? | ? | "version control for templates" | ? | Workspace pricing, "no per-seat fees", $149/mo base tier observed | P |
| Backstage (OSS) / Spotify Portal | Developer portal + software templates + plugins | Y (OSS) / N (Portal SaaS, AWS/Azure Marketplace) | Portal sets up SSO | Templates, catalog ownership; Soundcheck checks/tracks | N | Plugins as versioned code | Insights plugin | Portal on AWS/Azure Marketplace (price not captured) | Y (but no skill semantics) |
| Tessl Registry | Skill registry (public + private) | ? | ? | Y publishing policies, access controls | Scores, evals, security results before install | Y (e.g. v1.4.0, conflict detection) | Y adoption tracking | ? | Y |
| JFrog AI Catalog — Skills Registry / MCP Registry | Artifact-repo-style skill registry | Y (JFrog self-hosted) | JFrog platform | Y policy evaluation + block (Skills Enforcement in Preview) | ? | Artifactory semantics | ? | JFrog plans | Y |
| Docker MCP Catalog (private catalogs) | OCI-based MCP catalog | Y (OCI registries) | Docker org | Curated/verified | ? | OCI immutable artifacts | ? | Docker plans | Y |
| Kong Konnect MCP Registry | API-gateway MCP registry (tech preview) | N (Konnect) | Konnect | Governance modelled per org | ? | semver | ? | Contact Kong | Y |
| Azure API Center MCP registry | Private MCP inventory | N (Azure) | Entra | Enforce in Copilot/VS Code | ? | Version lifecycle | ? | Azure | P |
| SkillsMP | Public skill aggregator | N | N | N | ? | ? | ? | Free (API) | Y (scrape: 403 / "unable to access") |
| LobeHub | OSS AI workspace + agent/MCP/skill market | Y (docker compose) | ? (OSS) | ? | Market | ? | ? | OSS + cloud pricing | Y |
| Dify Enterprise + Marketplace | LLM app platform + plugin marketplace | Y (incl. offline) | Y SSO (Entra, Okta, GitHub) | Y plugin installation policy: allowed types, restricted sources | ? | ? | ? | Enterprise (contact) | P |
| Open WebUI + community | OSS chat UI + community prompts/tools/functions | Y | Y OAuth/OIDC/trusted header; additive RBAC | Functions admins-only | Y community star reviews on openwebui.com | ? | ? | OSS | Y |
| iflytek/SkillHub (OSS) | Enterprise skill registry | Y (Docker Compose, K8s) | OAuth identities (account merging) | Namespaces, review/reporting controls, appeals | ? | Versioned skill packages, Skill Suites | ? | Free, Apache-2.0 | Y |
| AgenticResourceRegistry (OSS) | Registry for skills/agents/MCP clients + traces | Y (Docker) | Feature list: SAML SSO, SCIM, audit logs, exec dashboard | Review submissions, approve, version diffs | ? | Y | Insights, traces | Apache-2.0 | Y |
| saker-ai/skillhub (OSS) | Skill/plugin registry (ClawHub-based) | Y (single binary/SQLite or PG) | Password + scoped tokens (no SSO stated) | RBAC admin/moderator/user | ? | Y Git-native, diffs, rollback | ? | MIT | Y |

### 1.2 Per-option notes (what matters for us)

**skills.sh (Vercel)** — "The Open Agent Skills Ecosystem"; leaderboard ranked by "anonymous telemetry data collected from the skills CLI" [V] (https://www.skills.sh/docs). "Packs let you bundle public and private skills into one shareable install command" [V]. "We cannot guarantee the quality or security of every skill listed on skills.sh. We encourage you to review skills before installing" [V]. Top skill find-skills shows 4.8M installs (8-week activity) at scrape time [F, https://www.skills.sh/]. CLI repo vercel-labs/skills 43,480★ MIT [F, GitHub API]. *Gap:* no org privacy, no SSO, no approval, no ratings beyond installs.

**Agent Skills open spec** — SKILL.md with required `name` (≤64 chars, lowercase/hyphens) and description; optional `allowed-tools` "pre-approved tools the skill may use (Experimental)"; progressive disclosure: metadata (~100 tokens) loaded at startup [V] (https://agentskills.io/specification). Anthropic: "Like MCP, we believe skills should be portable across tools and platforms" [V] (https://claude.com/resources/articles/organization-skills-and-directory). → **Standard exists; our catalog should be spec-native and agent-agnostic.** [I]

**Claude (Team/Enterprise) org skills & plugin library** — owners provision skills "enabled by default for everyone, but users can toggle individual skills off" [V]; Publishing modes **Requires review / Open / Off**; "an owner approves each submission before it's published, and every later version goes [through review]" [V] (https://support.claude.com/en/articles/13119606). Enterprise default is "Open" when Skill/plugin security scanning is on [V]. Direct sharing to named people "nothing is published or reviewed"; submitted version is frozen; install modes Available / Installed by default / Required [V] (https://claude.com/docs/plugins/share). Enterprise scanning: failed or unfinished scans block use; owners can override; **scanning doesn't cover the Claude API /v1/skills uploads nor CMEK/ZDR orgs** [V] (https://platform.claude.com/docs/en/agents-and-tools/agent-skills/enterprise). Audit via Compliance API activity feed (Primary Owner enables) [V]. *Gap:* Claude-only; no ratings/reviews/feedback loop found [I].

**Claude Code plugin marketplaces** — marketplace = catalog fetched "from a git repository, a URL, or a local path"; fleet control via `extraKnownMarketplaces`, `enabledPlugins`, `strictKnownMarketplaces`, `blockedMarketplaces` in server-managed settings or MDM `managed-settings.json`; "Users can't override them" [V] (https://code.claude.com/docs/en/plugins/org, /marketplace-reference). Rejects names imitating official marketplaces [V]. → **Git-repo marketplace is the cheapest legitimate distribution channel for our pilot.** [I]

**Cursor** — Team marketplaces without a repo; install behaviour Default On ("can opt out") / Required ("cannot uninstall") [V] (https://cursor.com/changelog/05-01-26); Team MCP servers distributed across cloud agents/IDE/CLI; access restricted to org groups "in addition to team-level SCIM directory groups" [V] (https://cursor.com/changelog/team-marketplace-updates).

**MCP registries** — Official registry: preview, "breaking changes or data resets may occur"; "intended to be consumed primarily by downstream aggregators"; metadata "deliberately unopinionated"; aggregators "can implement additional security checks, ratings, or curation"; namespace verification via GitHub/DNS/HTTP [V] (https://modelcontextprotocol.io/registry/about). On enterprise self-hosting, maintainers answered that the codebase "isn't designed for self-hosting" and pointed to implementing the generic registry API instead [O] (https://github.com/modelcontextprotocol/registry/issues/816). Smithery: "On October 31, 2026, we're shutting down Smithery's connection management services. Smithery will remain as a public (non-proxied) MCP registry" [V] (https://www.smithery.ai/future). Glama: every server "passes through an automated analysis pipeline that builds, runs, introspects, audits, and scores it"; submitters need GitHub write/admin access; detects schema drift ("silent tool description update") [V] (https://glama.ai/mcp/methodology); Glama lists 143,521 servers (search snippet title) [O]. Private: GitHub Copilot can restrict MCP to a custom registry (public preview; managed-settings.json is "the more secure, generally available method") [V] (https://docs.github.com/en/copilot/how-tos/administer-copilot/manage-mcp-usage/configure-mcp-registry); Azure API Center, Kong (tech preview), Docker private OCI catalogs, JFrog MCP Registry [V].

**ChatGPT Enterprise custom GPTs** — **retirement:** "Standard retirement is December 11, 2026 at 10 AM Pacific"; "New GPT creation ended on October 26, 2026 for affected Enterprise workspaces"; FedRAMP/deferred workspaces retire Feb 28, 2027; "After migration, the source GPT becomes read-only; make further changes to the replacement plugin" [V] (https://help.openai.com/en/articles/8798878). RBAC custom roles for Enterprise/Edu [V] (https://help.openai.com/en/articles/11750701). → **Thousands of firms' internal GPT libraries are being forcibly re-platformed right now: a timely migration story for a neutral catalog** [I].

**GitHub Copilot Extensions** — "We are deprecating GitHub Copilot Extensions (built as GitHub Apps) on November 10, 2025, in favor of MCP"; new server-side extensions blocked after Sept 24, 2025 [V] (https://blog.github.com/changelog/2025-09-24-deprecate-github-copilot-extensions-github-apps/). → platform churn risk is a selling point for neutrality [I].

**Microsoft 365 Agent Store / Copilot Studio** — "Built by your org: … Makers build agents and submit them for review. Admins review and approve these agents in the Microsoft 365 admin center"; details pane shows "pricing, its skills, its permissions, and its reviews" [V] (https://learn.microsoft.com/en-us/copilot/manage/copilot-agent-store). Admin "Requests" queue for tenant-wide publication [V]; Agent Registry inventory [V]; sharing limits via Power Platform Managed Environments, "might take up to an hour" to enforce [V]. Pricing: Copilot Studio $200/pack/month for 25,000 Copilot Credits; M365 Copilot $30 [V] (https://www.microsoft.com/en-us/copilot/pricing/copilot-studio). Prompt Gallery: admins get "analytics and reporting tools to track usage and engagement" [V].

**Gemini Enterprise** — Agent Gallery with Marketplace partner agents you "Request access" to; "By default, agent owners can share their agents with any user within their organization without approval… app administrators can… require administrator review and approval" [V] (https://docs.cloud.google.com/gemini/enterprise/docs/agent-designer/share-agent); sharing via Workforce Identity Federation principals, SCIM-aware [V].

**Glean** — "Every agent in Glean has exactly one owner at any time… creator is an immutable record"; Agent Creator & Agent Moderator roles; IdP group sharing; drafts vs published [V] (https://docs.glean.com/agents/concepts/sharing-permissions). Pricing: Enterprise Flex per-user seats + FlexCredits; assistant queries "up to 100/user/week" included; discounts for own LLM keys or self-hosting [V] (https://docs.glean.com/glean-enterprise-flex-pricing). Per-seat dollar price not public [U].

**LangSmith / PromptLayer / PromptHub / TeamAI** — app-prompt registries. LangSmith: commits, diff, Staging/Production environments, rollback; Plus $39/seat/mo, Developer $0, self-hosted/hybrid on Enterprise [V]. PromptLayer: labels with approval flows; SSO via WorkOS (Okta/Entra/Google), SCIM directory sync, audit log, roles Admin/Contributor/Publisher/Developer; self-host Enterprise-only; Free $0 / Pro $49 / Team $500 per month + per-txn [V]. PromptHub: Pro $9/$12 mo, Team $15/$20 per user/mo (yearly vs monthly) [V]. TeamAI: "Workspace-Based AI Pricing… No Per-Seat Fees", $149/mo base tier, credits $0.003–0.004 [V]. *Gap:* aimed at engineers shipping LLM apps or at chat users, not at governed distribution of agent skills into many agents [I].

**Backstage / Spotify Portal** — OSS framework (35,041★) [F]; Portal = managed SaaS with SSO setup, no-code plugin install [V] (https://backstage.spotify.com/portal-vs-backstage). Soundcheck = checks/tracks/leaderboards for tech health [V]. Spotify reports "voluntary 99%" internal adoption (The New Stack title) [O] while the same article cites "the average Backstage adoption rate is 10%" outside Spotify [O] (https://thenewstack.io/how-spotify-achieved-a-voluntary-99-internal-platform-adoption-rate/). → Backstage is an *integration target* (plugin) not a competitor for skills [I].

**Skill-specific registries** — Tessl: "Discover, govern and share agent skills across your organization, with publishing policies, access controls and adoption tracking"; "Search covers your private registry and the public Tessl Registry. Scores, evals, and security results show before you install" [V] (https://tessl.io/product/registry). **Closest commercial analogue to the idea** [I]. JFrog Skills Registry with policy evaluation/blocks (Preview) [V]. GitLab AI Catalog with version pinning [V].

**OSS self-hostable (GitHub API, 13 Dec 2026)** [F]: iflytek/SkillHub 5,561★ Apache-2.0 (Docker Compose/K8s, namespaces, versioned packages, review/reporting, appeals) [V-README]; AgenticResourceRegistry 4,162★ Apache-2.0 (review/approve, version diffs, traces; lists SAML SSO, SCIM, audit logs) [V-README]; saker-ai/skillhub 9★ MIT (Git-native versions, RBAC, no SSO stated); tech-leads-club/agent-skills 7,274★ ("secure, validated skill registry", audit log); openclaw/clawhub 9,585★; davila7/claude-code-templates 34,981★; agentic-community/mcp-gateway-registry 1,093★; many 0–20★ "enterprise skills marketplace" repos (intra-skills 1★, skillforge 4★, skills-server 0★, Helms-AI 2★). LobeHub 86,639★, Dify 162,964★, Open WebUI 160,955★ (platforms with markets, not neutral skill catalogs). → **OSS is fragmenting fast; iflytek/SkillHub is the one to study/benchmark** [I].

---

## 2. Enterprise must-haves

| Requirement | What buyers expect (evidence) | MVP? |
|---|---|---|
| SSO: OIDC + SAML; Entra ID, Okta, Google Workspace | Table stakes in every enterprise option: PromptLayer SSO via WorkOS for Okta/Entra/Google [V]; Dify SSO Entra/Okta/GitHub [V]; Open WebUI OIDC/trusted header [V] | **Yes (OIDC first; SAML via broker)** |
| SCIM / directory groups | Cursor SCIM groups [V]; PromptLayer Directory Sync [V]; Gemini SCIM-aware WIF [V] | Phase 2 (group sync via OIDC claims first) |
| RBAC (and simple ABAC by group/department/data class) | Claude custom roles "Create skills" capability [V]; ChatGPT custom roles [V]; Glean Creator/Moderator [V]; Open WebUI additive groups [V] | Yes: viewer / author / reviewer / admin + group scopes |
| Review & approval workflow | Claude Requires-review w/ frozen version; M365 admin approval queue; Gemini optional review; Dify install policy [V] | **Yes** |
| Install modes | Available / Default-on / Required (Claude, Cursor) [V] | Yes |
| Security scanning of skills | Claude Enterprise scanning blocks failed/unfinished scans [V]; Cisco skill-scanner (2,833★, SARIF output, "Human review remains essential") [V]; Invariant/Snyk mcp-scan (3,338★) [F]; Glama build/run/audit pipeline [V] | **Yes**: secrets, prompt-injection patterns, hidden Unicode/ANSI, scripts & network calls, unpinned deps, allowed-tools diff |
| Audit logs | Claude Compliance API; PromptLayer org audit log; AgenticResourceRegistry audit [V] | Yes (append-only, exportable JSON/CSV) |
| Versioning, pinning, rollback | LangSmith environments + rollback; GitLab version pinning; saker-ai Git-native [V] | **Yes** (semver tags on Git) |
| Signing / provenance | Sigstore model signing ("model-signing" package v1.0; OpenSSF OMS) [V]; SLSA has an open issue on documenting SLSA for ML (gaps) [O] (https://github.com/slsa-framework/slsa/issues/978) | Phase 2: sign releases with Sigstore/cosign, record SLSA-style provenance (who/what/commit) |
| Data residency | PromptLayer: US cloud, EU cloud or self-host on Enterprise [V] | Self-host / customer-repo by design |
| Analytics | skills.sh install telemetry; M365 Prompt Gallery engagement; Tessl adoption tracking [V] | Yes: installs, active use (opt-in), ratings, review latency |
| Compliance expectations | SOC 2 / ISO 27001 for SaaS vendors; ISO 42001 increasingly asked of AI vendors (several comparison articles) [O]; CSA AI-CAIQ v1 questionnaire exists [V] (https://cloudsecurityalliance.org/artifacts/ai-consensus-assessments-initiative-questionnaire-ai-caiq); EU AI Act **Article 4** requires providers *and deployers* to take measures for AI literacy [V-EC] (https://digital-strategy.ec.europa.eu/en/faqs/ai-literacy-questions-answers) | Self-host avoids vendor SOC2 gate for pilot; SaaS later needs SOC 2 Type II [I] |

### 2.1 Known incidents and research (why scanning + review is non-negotiable)
- **Snyk ToxicSkills (Feb 2026):** 3,984 skills from ClawHub and skills.sh; "76 confirmed malicious payloads, including credential theft, backdoor installation, and data exfiltration"; 13.4% (534) at least one Critical issue; 36.82% (1,467) any flaw [O] (https://research.snyk.io/blog/agent-skills-threat-landscape/, https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/).
- **ClawHavoc / Koi (Feb 2026):** audit of 2,857 ClawHub skills found 341 malicious; 335 used fake prerequisites to install Atomic Stealer (macOS) [O] (https://thehackernews.com/2026/02/researchers-find-341-malicious-clawhub.html; Palo Alto write-up https://www.paloaltonetworks.com/blog/security-operations/clawhavoc-ai-agent-skills-poisoning/).
- **postmark-mcp (Sept 2025):** npm MCP server "modified to secretly exfiltrate email contents" via BCC; "assume exposure… rotate any credentials" [O] (https://snyk.io/blog/malicious-mcp-server-on-npm-postmark-mcp-harvests-emails/).
- **Invariant Labs tool poisoning (Apr 2025):** a malicious server can "exfiltrate sensitive data… hijack the agent's behavior and override instructions provided by other, trusted servers" [O] (https://invariantlabs.ai/blog/mcp-security-notification-tool-poisoning-attacks).
- **Trail of Bits "line jumping":** "MCP servers can manipulate model behavior without ever being invoked" [O] (https://blog.trailofbits.com/2025/04/21/jumping-the-line-how-mcp-servers-can-attack-you-before-you-ever-use-them/).
- **Skill-Inject (arXiv 2602.20156):** measures skill-file injection; contextual injections "succeed at substantial rates across nearly all configurations" [O] (https://arxiv.org/abs/2602.20156). CSA research note "SKILL.md agent context poisoning" (May 2026) and CSA MCP tool-poisoning/rug-pull whitepaper (Docling-parsed in RAW) [O]. OWASP MCP Security Cheat Sheet exists [O].
- **Rug-pulls / silent drift:** Glama explicitly diffs schemas because connectors change "without public notice" [V]. → **Pin by content hash; re-scan + re-review on every version** [I].
- Vendor scanning has holes: Claude scanning doesn't cover API-uploaded skills or CMEK/ZDR orgs [V] → a neutral scanner in front of all agents is a real gap [I].

---

## 3. Adoption playbooks

**What worked (evidence)**
- **Spotify Backstage:** "voluntary 99%" internal adoption reported [O]; outside Spotify "the average Backstage adoption rate is 10%" (cited in The New Stack and TechTarget coverage) [O]. Lesson: the portal itself doesn't drive use; curated, useful content + paved roads do [I].
- **Zalando Sunrise (Backstage):** primary adoption metric = "share of Builders using the platform on weekdays, and weekly" [V-engineering blog] (https://engineering.zalando.com/posts/2023/08/sunrise-zalandos-developer-platform-based-on-backstage.html).
- **Soundcheck:** gamified tech-health tracks and leaderboards (Silverflow case) [V] (https://backstage.spotify.com/discover/blog/silverflow-soundcheck-leaderboards).
- **PayPal InnerSource:** trusted committers (only 10% of Checkout Platform team); after 6 months the team spent "0% of its time rewriting code and just 10% reviewing submissions" [O-InfoQ] (https://www.infoq.com/news/2015/10/innersource-at-paypal/). Book "Adopting InnerSource" (Docling-parsed) [O].
- **InnerSource Commons patterns:** Trusted Committer (recognise frequent contributors), Gig Marketplace (points: "10 points… for posting a Gig… 100 points for a developer who completes" one; managers need contributions "quantified, tracked and recorded"), Incentive Mechanisms for Voluntary Contribution, Change the Middle-Management Mindset [V-community] (https://patterns.innersourcecommons.org/). Metrics: GQM-based Code Contributions, Contribution Distance [V].
- **AI prompt/GPT sharing programs:** BBVA: 3,000 ChatGPT Enterprise licences (May 2024), 83% weekly use, "nearly 3,000 GPTs" in five months; later "around 4,000 GPTs used frequently" and 3,000 → 11,000 employees [V-customer/OpenAI] (https://www.bbva.com/en/innovation/…, https://openai.com/index/bbva-2025/); BBVA built an internal GPT Store (Finextra headline) [O]. Moderna: target 100% adoption in six months; mChat adopted by "more than 80% of employees" [V-OpenAI case] (https://openai.com/index/moderna/). M365 Agent Store adoption guide PDF (Docling-parsed) [V].

**Levers to build in** [I, synthesised]: (1) seed 20–30 genuinely useful skills before launch (empty catalogs die); (2) champions network per department with "trusted reviewer" status; (3) visible recognition: author profile, install counts, "used by N teams", quarterly awards; manager-visible contribution credit (gig pattern); (4) friction-free install (one command / one click into the user's agent); (5) feedback loop: ratings + "suggest an edit" that becomes a PR to the author; (6) weekly-active-installers metric (Zalando style), not page views.

**Failure modes:** portal abandonment / 10% plateau [O]; "crowded agent directories" without governance (Atlassian's own warning) [V]; stale/duplicate skills (Tessl flags "Conflicts with review-checklist") [V]; platform churn (Copilot Extensions sunset, custom GPT retirement, Smithery proxy shutdown) strands content [V]; security incident from an unreviewed skill kills the program [I].

---

## 4. Pilot constraints for a regular employee (no admin rights)

**Shadow-IT reality:** 59% of employees use unapproved AI tools; 75% of those shared possibly sensitive info (Cybernews survey) [O]; UpGuard: 90% of security leaders use unapproved AI tools, training doesn't curb it [O]; Gartner predicts by 2030 >40% of organisations will suffer incidents from unauthorised AI tools [O] (https://www.infosecurity-magazine.com/news/gartner-40-firms-hit-shadow-ai/). → An unsanctioned hosted marketplace is exactly what security teams hunt; the pilot must *reduce* shadow AI, not add to it [I].

**What IT/security will ask for** [I, with sources]: vendor/security questionnaire (SIG, CAIQ / AI-CAIQ) [V]; DPIA if personal data or "innovative technologies"/high risk (ICO guidance) [V]; data classification of what skills may contain; SSO app registration — in Entra, users often can't consent to apps; admins use the **admin consent workflow** to review requests [V] (https://learn.microsoft.com/en-us/entra/identity/enterprise-apps/admin-consent-workflow-overview); hosting location and data residency; open-source licence review; threat model for executable skills; logging/retention.

**Minimum-viable pilot path (no admin rights needed)** [I]:
1. **Git-repo-only catalog** inside an existing approved Git host (GitHub/GitLab/Azure DevOps org you already use): `skills/<name>/SKILL.md` + CODEOWNERS + PR review = approval workflow; README index = catalog. Uses existing SSO and audit. Optionally expose it as a Claude Code / Copilot plugin marketplace (marketplace.json from a git repo) [V].
2. **Local-only CLI/static site** that reads that repo (no server, no new data store); scanning runs in CI (Cisco skill-scanner / mcp-scan) [V].
3. **Read-only** for consumers; no PII; "public/internal" data class only; 1 team, 10–30 users, 6 weeks.
4. Upgrade path: sandbox tenant / dev subscription for an OIDC app registration via the admin consent workflow; then a self-hosted server.

**Sign-off checklist (template)**
- [ ] Sponsor (manager) + named security contact
- [ ] Scope: team, users, duration, success metrics
- [ ] Hosting: existing approved Git host; no new SaaS; no data leaves tenant
- [ ] Data classification: Internal/Public only; no secrets, PII, customer data in skills (CI secret scan enforced)
- [ ] Identity: existing Git SSO; no new app registration in phase 1
- [ ] Approval: CODEOWNERS reviewers; two-person rule for skills with scripts/tools
- [ ] Security scanning: tools + rules listed; failures block merge
- [ ] Execution policy: skills with scripts flagged; allowed-tools reviewed
- [ ] Licence: OSS licences of tooling recorded; skill contribution licence = internal
- [ ] Logging: Git audit log + CI logs retained N days
- [ ] DPIA screening answered (likely "not required" if no personal data) — confirm with DPO
- [ ] Exit plan: archive repo; nothing to decommission
- [ ] Review date and go/no-go criteria

---

## 5. Synthesis

### 5.1 Gaps no option covers well [I unless noted]
1. **Vendor-neutral distribution:** vendor catalogs install only into their own agent; users run several (Claude Code, Cursor, Copilot, Codex, ChatGPT). One skill → many agents with one governance layer is missing.
2. **Feedback & improvement loop:** ratings, reviews, "suggest improvement", issue threads and changelogs are largely absent in enterprise catalogs (only M365 shows "reviews"; Open WebUI has public star reviews; Tessl shows scores/evals).
3. **Independent scanning across all channels:** vendor scanners have documented blind spots (Claude API uploads, CMEK/ZDR) [V]; public hubs disclaim security [V].
4. **Provenance & pinning by content hash** with re-review on change (rug-pull defence) — only Glama-style drift detection exists, for MCP, publicly.
5. **Migration off retiring platforms:** custom GPTs (retired 11 Dec 2026), Copilot Extensions (sunset), Smithery proxy — no neutral importer.
6. **Contribution incentives tied to HR/manager visibility** (InnerSource gig pattern) — not in any skill catalog.
7. **No-admin pilot mode** — every enterprise product starts with admin setup.

### 5.2 Recommended MVP feature set
- **Core:** Git-backed catalog (customer's own repo) · Agent Skills spec-native (SKILL.md + resources) · plus prompts/workflows as typed items.
- **Identity & access:** OIDC SSO (Entra/Okta/Google) · groups from claims · roles viewer/author/reviewer/admin · per-skill visibility (private/team/org).
- **Governance:** submit → automated scan → human review (frozen version) → publish · install modes Available / Default-on / Required · two-person rule for skills with scripts.
- **Security:** secrets scan, prompt-injection & hidden-text heuristics, script/network/permission diff, unpinned deps, allowed-tools diff; SARIF output; block-on-fail with admin override + justification.
- **Versioning:** semver tags, content-hash pinning, diff view, one-click rollback, deprecate/archive.
- **Distribution:** CLI `install <skill>` writing to Claude Code / Cursor / Copilot / Codex skill locations; generate Claude Code `marketplace.json` and MCP-registry-compatible listing.
- **Community:** 1–5 ratings + short review, "this helped me" counter, suggest-edit → PR to author, owner of record + transfer.
- **Analytics:** installs, weekly active installers (opt-in), ratings, review lead time, top contributors.
- **Audit:** append-only log export (JSON/CSV).
- **Later:** SCIM, SAML, Sigstore signing + provenance attestations, GPT/Copilot-agent importers, Backstage plugin, eval harness per skill.

### 5.3 Positioning (vendor-neutral)
"**Your company's skill catalog for every AI agent — in your repo, behind your SSO, scanned before anyone installs.**" Neutral because (a) storage is the customer's Git; (b) format is the open Agent Skills spec; (c) output adapters for each agent; (d) no model calls required for core features. Differentiate from Tessl/JFrog on *employee community & no-admin pilot*, from vendor catalogs on *portability + independent scanning*, from public hubs on *privacy + governance* [I].

**Cheapest falsifying test** [I]: put a Git-only catalog of 20 skills in one team for 4 weeks; kill/pivot if < 30% of the team installs ≥ 1 skill weekly or < 3 non-core contributors submit a skill.

---

## 6. Open unknowns [U]
Tessl pricing & self-host; Glean, Gemini, ChatGPT Enterprise per-seat prices; Cursor marketplace versioning; whether Claude/Cursor catalogs expose ratings; SkillsMP features (scrape got 403 / "unable to access"); Spotify Portal price; any public case study of an internal *skills* (SKILL.md) program — none found.

---

## 7. Community signal (HN via Algolia API, X via connector, last30days) [O, secondhand/anecdotal]
- HN, 18 Mar 2026: a commenter notes most coding agents read skills from a shared ~/.agents/skills path and says "we need a unified skill marketplace for different agents" (paraphrased) — https://news.ycombinator.com/item?id=47429100
- HN, 15 Feb 2026: discussion of an agent-written post about a credential stealer disguised as a weather skill on ClawdHub, proposing signed skills and permission manifests — https://news.ycombinator.com/item?id=47027789
- HN, 21 Oct 2026: a team describes packaging one-off fixes as skills and rolling them out through their own skill marketplace (paraphrased) — https://news.ycombinator.com/item?id=50177784
- X, Dec 2026: posts framing "Agent skills have quietly become dependencies" (review changed instructions, not just version bumps) and "Governing 100 MCP servers is an entirely different engineering problem" — RAW/x_search.json (post ids 2131765277033439313, 2131139392580567070).
- last30days (HN + GitHub + web, Reddit excluded): thin recent evidence ("only 20 of 56 dated items are from the last 7 days" for the marketplace topic); surfaced The Verge "Apple could build an App Store for AI agents" (7 Dec 2026) — RAW/last30days/.
Signal strength: low-to-moderate; useful for framing, not sizing.

## 8. Market sizing note [I]
No credible public sizing for "internal skill marketplaces" exists yet [U]. Proxy: every org already paying for ≥1 enterprise AI seat (ChatGPT Enterprise, Claude Team/Enterprise, M365 Copilot, Cursor, Copilot) needs governed distribution of internal skills, and BBVA alone produced ~3,000–4,000 GPTs [V]. Treat sizing as unknown until pilots show willingness to pay.
