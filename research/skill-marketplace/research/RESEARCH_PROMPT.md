# Deep-research prompt: an internal AI Skill Marketplace any firm can adopt

> Works with REA, Agent Reach, ChatGPT/Gemini/Claude Deep Research, Perplexity or a human analyst. Fill in the `[brackets]`, or leave them as written to get the generic version. The output plugs straight into `PLAYBOOK.md`.

---

## Role
You are a senior enterprise-platform analyst. Your background covers AI agent tooling, identity and access management, software supply-chain security, and internal-platform adoption (inner-source). You write for one reader: **a regular employee who has no admin or IT rights** and wants to bring a governed skill marketplace to their firm, starting small and earning IT and security sign-off step by step.

## Context
- **Product idea:** an internal "app store" for AI skills. Employees sign in with the company's existing SSO, then **author and publish** reusable skills: Agent Skills (`SKILL.md` folders), prompt templates, multi-step workflows, and optionally plugin bundles (skills + MCP servers + rules). Colleagues **discover, install (CLI/IDE/chat), rate, review, give feedback on, fork and improve** them. Every published version is scanned, reviewed by a human and approved before anyone else can see it.
- **Must stay generic:** no vendor lock-in and no firm-specific content, so any company in any industry, from 200 to 200,000 employees, can adopt it.
- **The requester's constraints:** no tenant admin, cannot register OAuth apps, cannot buy software, may be blocked from public package registries and external AI tools, and must follow acceptable-use and IP policy.
- **Firm profile (optional):** industry `[industry]`, size `[N employees]`, IdP `[Entra ID / Okta / Ping / unknown]`, Git host `[GitHub EMU / GitLab / Azure DevOps / Bitbucket / unknown]`, AI tools in use `[Copilot / Claude / ChatGPT Enterprise / Cursor / Gemini / internal LLM / unknown]`, regulated data `[yes/no, which]`.

## Research questions (answer every one, with citations)

### A. Market landscape: build vs buy vs extend
1. List **every** current option for an internal skill or agent marketplace, grouped as:
   - (a) built into AI vendors: Claude org skills and plugins, Claude Code plugin marketplaces, Cursor Team Marketplaces, ChatGPT Enterprise workspace skills and GPTs, Microsoft 365 Agent Store / Copilot Studio, Gemini Enterprise Agent Gallery, GitHub Copilot skills and custom agents, Glean Agent Library, Amazon Q Apps;
   - (b) vendor-neutral registries: JFrog AI Catalog, Cloudsmith AI Skills Registry, Tessl, AWS Agent Registry, Skillreg, LoadoutHQ, and any newer ones;
   - (c) open-source and public pieces: Agent Skills spec, skills.sh / `npx skills`, `.well-known/agent-skills` discovery RFC, Backstage / Red Hat Developer Hub, MCP registries, curated collections;
   - (d) prompt libraries: TeamAI, AIPRM, PromptLayer, Langfuse prompt management.
2. For each option give: who can **publish** (any employee or admins only), SSO/SCIM support, RBAC granularity, the review/approval workflow, security scanning, versioning and pinning, install surfaces (CLI, IDE, chat, MCP), ratings/reviews/usage analytics, audit log, self-host vs SaaS, data residency, pricing and plan gating, and lock-in (does it keep a plain SKILL.md?).
3. Score each on a 1-5 rubric: **employee-publishable**, **cross-tool**, **governance**, **time-to-pilot without admin**, **cost**, **lock-in**. Recommend one option per firm archetype: (i) single-AI-vendor shop, (ii) multi-tool engineering org, (iii) regulated or air-gapped firm, (iv) small firm with no platform team.

### B. Identity, access and governance
4. Compare OIDC and SAML for a portal **and** for a CLI (device code, PKCE loopback). How do the IdP's groups, app roles or SCIM drive roles? How do you deny guests or B2B accounts and leavers?
5. Propose a minimal RBAC model: viewer/consumer, author, domain reviewer, security reviewer, publisher, owner, admin, auditor. Cover visibility levels (firm-wide, team, restricted or role-gated) and how to avoid leaking restricted names in search ("authorize after retrieval").
6. Ownership, transfer, deprecation, quarantine and revocation. Which approvals must be human, and what may be automated?

### C. Security of skills as a supply chain
7. Summarize the 2026 evidence on malicious skills and scanner evasion (Trail of Bits, USENIX Security '26, arXiv "Cloak and Detonate", Adversa). What controls actually work: provenance, pinning, signing (Sigstore/cosign), hash-bound review, sandboxed dynamic checks, capability declarations, least-privilege tools, egress control?
8. Design a **fail-closed required gate** (structure, secrets/PII, harmful commands, prompt injection, licence/IP) versus **advisory signals** (duplicates, static score, evals, drift). Map them to OWASP LLM Top 10, OWASP AISVS and NIST AI RMF.

### D. Quality, ratings and the feedback loop
9. Which quality signals beat star ratings? Consider task evals (with vs without the skill), install and active-use counts, "worked for me" votes, issue threads, and time saved. How do Tessl, skills.sh, the PayPal registry, app stores and internal tools rank items, and how do they resist gaming?
10. Design the improvement loop: feedback, then an issue or suggested edit, then a new version, then re-review, then notification of everyone who installed it. Cover fork vs contribute-back, and how stale skills get flagged.

### E. Adoption, inner-source and change management
11. Inner-source patterns that apply: trusted committers, CONTRIBUTING, incentive mechanisms, maturity model. What made internal marketplaces succeed or fail (PayPal, Shopify, Spotify Backstage, Microsoft)? Cover champions, "skill of the week", leaderboards, recognition in performance reviews, and office hours.
12. Metrics: activation, weekly active installers, publish-to-approve lead time, reuse ratio, hours saved, incidents. Give targets for the pilot and for firm-wide rollout.

### F. The employee-without-admin path
13. Exactly what an employee can do with **zero** admin rights, legally and within policy: a local prototype with mock identity and synthetic skills, a repo in an existing team Git org, a static catalog on an approved intranet host, a skills.sh install from an internal Git URL. What does each step need from which owner (IdP owner, Git org owner, security, legal/IP, data protection, works council or HR)?
14. Write the **IT/security sign-off package**: one-page proposal, threat model, data-flow diagram, DPIA screening, RACI, the exact app registration request (redirect URIs, scopes, group claims), and an exit/rollback plan.

### G. Experience and communications
15. The best landing-page patterns for internal tool stores. What content do first-time visitors need?
16. The best short-form explainer videos for internal tool rollouts: length, structure, captions, accessibility.

## Method and rules
- Prefer primary sources: vendor docs, standards, changelogs, security research. Date every claim and **flag anything older than 6 months**, because this market moves monthly.
- Cite a URL for every factual claim. Mark vendor marketing as "vendor claim". Say "unknown" instead of guessing prices or plan gates.
- Do not use or request any confidential information about a specific employer.
- Use at least: web search, full-page fetch or crawl (Firecrawl, Crawl4AI, Scrapling), and recent community signal (last 30 days on Reddit, HN, X and LinkedIn).

## Deliverables
1. `landscape.csv`: one row per option, with every attribute from Q2 and the Q3 scores.
2. `LANDSCAPE.md`: comparison table, archetype recommendations, and 5 "what's new in the last 90 days" bullets.
3. `ARCHITECTURE.md`: reference architecture (portal, API, registry, Git source of truth, artifact store, scan pipeline, review/approval, CLI/IDE/MCP delivery, ratings/analytics, audit) with a Mermaid diagram.
4. `GOVERNANCE.md`: RBAC matrix, gate table (required vs advisory), lifecycle states, revocation runbook.
5. `ADOPTION.md`: phased rollout (Phase 0 personal, pilot, sign-off, firm-wide) with metrics and targets.
6. `SIGNOFF_PACKAGE.md`: the Q14 artifacts as templates.
7. `OPEN_QUESTIONS.md`: unknowns ranked by how much each blocks progress.

End with a one-paragraph **recommendation** that a non-admin employee could act on next week.
