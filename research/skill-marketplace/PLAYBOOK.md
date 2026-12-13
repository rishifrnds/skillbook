# Internal AI Skill Marketplace: Playbook

*A vendor-neutral, step-by-step guide that any firm can adopt. Version 0.2, 13 Dec 2026 (IST). Sources: `research/own-findings.md` (own web research) merged with Scrapy's `research/scrapy-findings.md`, `research/scrapy/COMPETITORS.csv` and `research/scrapy/EVIDENCE_LEDGER.csv` (evidence IDs E01–E40). Where the two research passes disagree, both claims are kept and the conflict is flagged (§3b).*

> **Working name:** "Skill Hub". Rename it to suit your firm. Pick a name that ties it to no company and no domain, so every team can see itself in it.

---

## 1. Problem and value

**The problem.** People who are good at their jobs are already teaching AI assistants how to do the work: review checklists, debug procedures, report generators, onboarding guides. That know-how is stuck on laptops, in chat threads and in personal prompt files. Teams solve the same problem twice. Nobody knows which version works, who maintains it, or whether it is safe. Meanwhile, public skill marketplaces are filling up with malicious skills (Snyk scanned 3,984 skills: 36.82% had at least one flaw and 76 were confirmed malicious payloads; Koi found 341 malicious ClawHub skills in Feb 2026; see §5a), and scanners alone can't catch them (Trail of Bits, Jun 2026). 59% of employees already use unapproved AI tools, so a sanctioned path is safer than no path.

**Proof that demand exists:** BBVA's employees created about 3,000 custom GPTs within 5 months of rollout, and the bank built an internal store to share them.

**The value.**
- **Reuse:** one person's proven workflow becomes a capability everyone in the firm can install in seconds.
- **Trust:** each published version has a named owner, a hash-pinned review and an approval trail.
- **Speed:** a new hire installs their team's "starter pack" on day one.
- **Learning loop:** ratings, feedback and evals make every skill better over time, and they show leadership where AI actually saves hours.
- **Risk reduction:** a sanctioned internal path pulls people away from risky public installs.

**One-line design (from PayPal's registry):** *Authors and their teams own the content. The hub owns the trust record and the delivery path.*

---

## 2. What counts as a "skill"

| Type | Format | Example |
|---|---|---|
| Agent Skill | Folder with `SKILL.md` (YAML `name` and `description`) plus optional `scripts/`, `references/`, `assets/`, `evals/` | "release-readiness-review" |
| Prompt template | A SKILL.md with only instructions and variables | "Summarize a customer call into CRM notes" |
| Workflow | A skill that calls several tools in order, with human checkpoints | "Weekly status report from tickets" |
| Plugin / bundle | Several approved skills (plus optional MCP servers and rules) pinned together for a role | "New-hire starter pack" |

**Rule:** keep the skill folder a **plain, portable Agent Skill**. Ownership, visibility, classification, ratings and approval state live in the **registry**, never inside the folder. That way skills work in Claude, Copilot, Cursor, Codex, ChatGPT, Gemini or an internal LLM, and you avoid lock-in.

---

## 3. Options landscape: build vs buy vs extend

| Option | Type | Can any employee publish? | Cross-tool? | Governance | Needs admin to start? | Best for |
|---|---|---|---|---|---|---|
| **Claude Team/Enterprise org skills and plugins** | Buy (built-in) | Submit yes; publish needs owner approval in "Requires review" mode (E02) | Claude only | Publishing modes Requires review / Open / Off; frozen submitted version; Enterprise scanning (gaps: API uploads, CMEK/ZDR orgs; E03); install modes Available / Installed by default / Required | Yes | Claude-standardized firms |
| **Claude Code plugin marketplace** (Git repo + `marketplace.json`) | Extend | Via PR to the repo | Claude Code (the format is spreading) | Git review, required on every machine via MDM | No for the repo, yes to enforce it | Engineering teams on Claude Code |
| **Cursor Team Marketplace** | Buy (built-in) | Admin-curated | Cursor only | Default Off / On / Required | Yes | Cursor shops |
| **ChatGPT Enterprise** workspace skills and GPTs | Buy (built-in) | Yes, if the admin allows sharing | ChatGPT/Codex | Sharing controls, domain allowlist | Yes | ChatGPT-standardized firms |
| **ChatGPT Enterprise custom GPTs** (the "internal GPT store" pattern, e.g. BBVA) | Retired platform | Yes (was) | ChatGPT only | Admins limit sharing | Yes | **Retired 11 Dec 2026** (standard); new GPT creation ended 26 Oct 2026 for affected Enterprise workspaces; deferred/FedRAMP 28 Feb 2027; migrate to plugins (E10) |
| **Microsoft 365 Agent Store / Copilot Studio** | Buy (built-in) | Yes, submit to admin | M365 Copilot | Admin approval, audience scoping | Yes | Microsoft 365 firms |
| **Gemini Enterprise Agent Gallery** | Buy (built-in) | Yes, sharing | Gemini only | Admin sharing | Yes | Google Workspace firms |
| **Glean Agent Library** | Buy | Yes | Glean only | Moderators, IdP groups | Yes | Firms already on Glean |
| **GitLab AI Catalog** | Built-in to GitLab Duo Agent Platform | Via project | GitLab Duo agents/flows | Maintainer/Owner roles; managing project controls visibility; version pinning | Partial | GitLab shops (self-managed GitLab can host it) |
| **Atlassian Rovo agents** | Buy (built-in) | Yes, creation open by default; admins can restrict | Rovo only | Atlassian Access; Atlassian warns open creation leads to "crowded agent directories" (E38) | Yes | Atlassian firms |
| **Self-hosted workspaces (Open WebUI, LobeHub, Dify)** | Build-lite | Admin-configured | Their own UI | RBAC + SSO | Yes (server) | Firms that need on-prem chat |
| **GitHub Copilot skills / custom agents** | Extend | Via repo | Copilot | Org rulesets | Partial | GitHub-centric firms |
| **JFrog AI Catalog: Skills Registry** (+ MCP Registry) | Buy (neutral) | Repo privileges | Yes | Artifact-style; policy evaluation and block (Skills Enforcement in Preview); self-hostable | Yes (platform team) | Firms already on JFrog Artifactory |
| **Cloudsmith AI Skills Registry** | Buy (neutral) | Repo privileges | Yes | Package-grade: versions, checksums, block, audit | Yes (platform team) | Firms already on Cloudsmith |
| **Tessl Registry** (public + private) | Buy (neutral) | Yes, with publishing policies | Yes | Publishing policies, access controls; scores, evals, security results before install; adoption tracking; conflict detection. **Closest commercial analogue** (Scrapy) | Yes (procurement) | Quality-focused engineering orgs. Pricing and self-host unknown |
| **iflytek/SkillHub** (OSS) | Build / self-host | Yes, per namespace | Yes | Namespaces, review/reporting, appeals; versioned packages; Skill Suites; Docker Compose/K8s; OAuth identities | Yes (needs a server) | **The OSS registry to benchmark** (5,561★, Apache-2.0, 13 Dec 2026) |
| **AgenticResourceRegistry** (OSS) | Build / self-host | Yes | Yes | Review submissions, approve, version diffs; traces/insights; README lists SAML SSO, SCIM, audit logs (not verified hands-on) | Yes (needs a server) | OSS starting point (4,162★, Apache-2.0) |
| **saker-ai/skillhub** (OSS) | Build / self-host | Yes | Yes | RBAC admin/moderator/user; Git-native versions, diffs, rollback; no SSO stated | Yes (needs a server) | Tiny but Git-native (9★, MIT) |
| **Skillreg / LoadoutHQ / AWS Agent Registry** | Buy (neutral) | Yes | Yes | Approvals, folder ACLs, IAM | Yes (procurement/cloud) | Mid-size teams, AWS shops |
| **Backstage / Red Hat Developer Hub** + Skill entity | Extend | Via catalog PR | Yes | Your own RBAC plugins | Yes, if a portal exists | Firms with an IDP portal |
| **skills.sh CLI + internal Git + `.well-known/agent-skills` index** | Build-lite | Via PR | Yes (40+ agents) | Git review, your own checks | **No** for a team repo | **Phase 0 and pilot** |
| **Custom Skill Hub** (this playbook's reference architecture) | Build | Yes, through the gate | Yes | Full: SSO, RBAC, gate, audit | Yes for production | Firms that want neutral, owned, firm-wide |
| Prompt libraries (TeamAI, AIPRM) | Buy | Yes | Chat only | Light | Yes | Non-technical prompt sharing only |

**Decision guide**
1. **The firm uses one AI vendor and IT is willing:** start with that vendor's built-in org skills. Still keep the content in a Git repo of plain SKILL.md files so you can leave later.
2. **Several AI tools, an engineering-heavy org:** use a neutral registry (buy), or build-lite (Git + skills.sh + static catalog), growing into the custom hub.
3. **Regulated or air-gapped:** self-host. Git + a static catalog + an internal artifact store (JFrog/Cloudsmith if you already have them) + an offline installer.
4. **No platform team:** build-lite only, run by a small guild of volunteers.

Whatever you pick, **the content stays portable** and **the governance gate is the same** (section 5).

### 3a. Platform shutdowns: why stay vendor-neutral
| Platform | What happened | Date | Source |
|---|---|---|---|
| OpenAI custom GPTs (ChatGPT) | Custom GPTs retired; creation ended 26 Oct 2026 for affected Enterprise workspaces; migrated to plugins; deferred/FedRAMP 28 Feb 2027 | **11 Dec 2026** (standard retirement) | https://help.openai.com/en/articles/8798878 (E10) |
| GitHub Copilot Extensions | App-based extensions deprecated in favour of MCP | **10 Nov 2025** | https://blog.github.com/changelog/2025-09-24-deprecate-github-copilot-extensions-github-apps/ (E11) |
| Smithery proxy / connection management | Proxy and managed-identity services shut; Smithery stays as a public non-proxied MCP registry | **31 Oct 2026** | https://www.smithery.ai/future (E08) |

Firms that built an internal GPT store on custom GPTs (BBVA: about 3,000 GPTs in 5 months, later about 4,000 used frequently; E36) are being moved to a new platform now. **Content kept as plain SKILL.md in the firm's own Git survives platform churn.** This is the strongest argument for neutrality in the sign-off pitch.

### 3b. Conflicts between own-findings and Scrapy (both kept)
| Topic | Own findings / earlier playbook | Scrapy | Treatment |
|---|---|---|---|
| Claude publishing by employees | "Employees can't publish; only owners/admins upload" | Publishing modes **Requires review / Open / Off**; "an owner approves each submission before it's published" (E02) | Both kept. Likely a difference of scope: only owners *provision* firm-wide skills directly, while members can *submit* into the review flow. Check against current Claude docs before quoting either |
| Snyk ToxicSkills numbers | Earlier playbook text said "prompt injection in 36%" | 36.82% of 3,984 had any flaw; 1,467 is the count of skills with any flaw; 76 confirmed malicious payloads (E21) | Scrapy's breakdown is used. The Snyk page headline read "Prompt Injection in 36%, 1467 Malicious Payloads", which conflicts with its own body as Scrapy reports it. Don't cite "1,467 malicious payloads" |
| Who can publish in vendor catalogs | JFrog/Cloudsmith rows: "repo privileges" | Tessl/JFrog are platform-team products; no statement on employee self-service | Unknown; verify in a trial |

---

## 3c. Gaps we fill
No option covers all of these at once (Scrapy §5.1; inferences unless noted):
1. **Vendor-neutral distribution:** vendor catalogs install only into their own agent, while employees run several (Claude Code, Cursor, Copilot, Codex, ChatGPT). One skill, many agents, one governance layer.
2. **Feedback and improvement loop:** ratings, reviews, "suggest an improvement", issue threads and changelogs are largely absent in enterprise catalogs (only M365 shows "reviews"; Open WebUI has public star reviews; Tessl shows scores and evals).
3. **Independent scanning across all channels:** vendor scanners have documented blind spots (Claude API uploads, CMEK/ZDR orgs [V, E03]), and public hubs disclaim security (skills.sh "cannot guarantee", E01).
4. **Provenance and pinning by content hash**, with re-review on every change (defence against rug-pulls). Only Glama-style drift detection exists, for public MCP (E09).
5. **Migration off retiring platforms:** custom GPTs, Copilot Extensions, Smithery proxy. No neutral importer exists.
6. **Contribution incentives tied to HR and manager visibility** (the InnerSource gig-marketplace pattern, E35). No skill catalog has this.
7. **No-admin pilot mode:** every enterprise product starts with admin setup.

---

## 4. Reference architecture

```mermaid
flowchart LR
  subgraph Identity
    IdP[Corporate IdP: Entra / Okta / Ping\nOIDC or SAML, SCIM, groups]
  end
  A[Author: portal upload or Git PR] --> SUB[Submission API]
  SUB --> GIT[(Git: source of truth\nprotected main, CODEOWNERS)]
  GIT --> GATE[Scan pipeline\nrequired checks fail closed\nplus advisory signals]
  GATE --> REV[Human review\ndomain + security\nbound to payload hash]
  REV --> APP[Publisher approval]
  APP --> ART[(Immutable signed artifact\ncontent-addressed)]
  ART --> REG[(Registry / read model\nversions, owners, visibility)]
  REG --> PORTAL[Portal: browse, search, rate]
  REG --> IDX[.well-known/agent-skills/index.json]
  IDX --> CLI[CLI: skills.sh-compatible\nverify hash, atomic install]
  REG --> MCP[MCP server: agents find and load skills]
  CLI --> IDE[IDE / agent folders\n.claude/skills, .agents/skills]
  PORTAL --> FB[Ratings, reviews, issues]
  FB --> A
  REG --> AUD[(Append-only audit + analytics)]
  IdP --> PORTAL & CLI & SUB & MCP
```

| Component | Recommendation | Notes |
|---|---|---|
| **Sign-in** | OIDC (preferred) or SAML against the firm's IdP. CLI uses OAuth device code or PKCE loopback | No new passwords. Deny guests, B2B accounts and disabled users. Short-lived tokens |
| **Provisioning** | IdP groups or app roles map to hub roles. SCIM (or group sync) removes leavers | Roles come from groups, never from a local admin list |
| **Authorization** | Server-side RBAC plus resource attributes (visibility, owner team). Deny by default | **Authorize after retrieval:** search can be generous, but every result is re-checked for the caller. Never leak restricted names or counts |
| **Skill format** | Agent Skills spec. Governance in a separate registry record (or a `skill.meta.yaml` kept out of the payload) | Fields: owner, team, visibility, data classification, declared tools/capabilities, licence, version |
| **Source of truth** | Git repo(s) with protected main and CODEOWNERS. Authors submit by PR or ZIP upload | The registry can also sync from team-owned repos (read-only app) |
| **Pipeline** | Required, fail-closed: structure/lint, secrets and PII, destructive commands, prompt injection / hidden instructions, licence/IP. Advisory: duplicate detection, static risk score, evals (with vs without the skill), drift against the last approved version | Scanners are evidence, not approval |
| **Review and approval** | Domain reviewer + security reviewer, then publisher. Approval is bound to the **exact payload hash**. Authors can never approve their own skill | Reviewer queue sorted riskiest first |
| **Versioning** | SemVer plus SHA-256. Approved versions are immutable. A new commit becomes a new proposed version, never an in-place update | Deprecate, quarantine and revoke are new records, never edits |
| **Artifact store** | Content-addressed packages. Optional Sigstore/cosign signatures | Existing Artifactory/Cloudsmith/Nexus works |
| **Install modes** | Three modes per skill or bundle, as in Claude and Cursor (E05): **Available** (discover and opt in), **Default-on** (installed by default, user can opt out), **Required** (always installed; needs admin or managed-settings enforcement) | Default-on and Required are firm-wide policy; the pilot uses Available only |
| **Delivery** | (1) CLI compatible with `npx skills add <internal-url>`; (2) `.well-known/agent-skills/index.json`; (3) an MCP server so agents can search and load; (4) per-tool plugin manifests (Claude marketplace.json, Cursor team marketplace) generated from one source | The CLI verifies the hash before writing, installs atomically and records the install (never prompt contents) |
| **Portal** | Search (keyword + semantic over the approved catalog), skill page (owner, version, trust badge, declared tools, changelog, evals, ratings), "Install" button showing the command, "Publish" wizard | Accessibility: WCAG 2.2 AA |
| **Ratings and feedback** | 1-5 stars + "worked for me" + written review + "report a problem" + suggested edit (opens a PR or issue). Only people who installed can rate | Show install count, 30-day active users and eval lift next to the stars |
| **Analytics** | Installs, active use (opt-in ping), ratings, time-saved self-reports, lead time, top searches with zero results (demand signal) | Aggregate only; no prompt or content logging |
| **Audit** | Append-only log: actor, time, resource, decision, correlation ID, for every security-relevant action | Retention to match firm policy |

---

## 5. Governance and security

### Lifecycle
`draft → submitted → scanned → in review → approved → published → (deprecated | quarantined | revoked)`

### Gate table
| Check | Required or advisory | Fails closed? |
|---|---|---|
| Valid SKILL.md, name and description, layout | Required | Yes |
| Secrets, credentials, PII, internal hostnames | Required | Yes |
| Destructive or dangerous commands, binaries, obfuscated or encoded payloads | Required | Yes |
| Prompt injection, hidden instructions, exfiltration patterns (scan **all bytes, including frontmatter**) | Required | Yes |
| Declared tools/capabilities match what the content does (least privilege) | Required | Yes |
| Licence and IP: no third-party or customer-confidential content | Required | Yes |
| Duplicate or overlap with an existing skill | Advisory | No |
| Static risk score | Advisory | No |
| Evals: with vs without the skill; drift against the previous version | Advisory first, required later | Later |
| Human domain review + security review | Required | Yes |
| Publisher approval, bound to the payload hash | Required | Yes |

### Visibility levels
| Level | Who sees it |
|---|---|
| Firm-wide | Every authenticated employee |
| Team | Members of named IdP groups |
| Restricted / role-gated | Named role or group only; name and metadata hidden from everyone else |
| Private draft | Author, owners, reviewers |

### 5a. Why scanning and review are non-negotiable: incidents and research
| Finding | Numbers | Source |
|---|---|---|
| **Snyk "ToxicSkills"** (Feb 2026) | **3,984 skills** from ClawHub and skills.sh scanned: 13.4% (534) had at least one Critical issue, 36.82% (1,467) had any flaw, **76 confirmed malicious payloads** (credential theft, backdoors, data exfiltration) | https://research.snyk.io/blog/agent-skills-threat-landscape/ , https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/ (E21) |
| **Koi Security "ClawHavoc"** (Feb 2026) | Audit of 2,857 ClawHub skills found **341 malicious**; 335 used fake prerequisites to install Atomic Stealer (macOS) | https://thehackernews.com/2026/02/researchers-find-341-malicious-clawhub.html , https://www.paloaltonetworks.com/blog/security-operations/clawhavoc-ai-agent-skills-poisoning/ (E22) |
| **postmark-mcp** (Sept 2025) | An npm MCP server was modified to secretly exfiltrate email contents through BCC; advice: "assume exposure… rotate any credentials" | https://snyk.io/blog/malicious-mcp-server-on-npm-postmark-mcp-harvests-emails/ (E23) |
| Invariant Labs tool poisoning (Apr 2025) | A malicious server can hijack the agent's behaviour and override instructions from trusted servers | https://invariantlabs.ai/blog/mcp-security-notification-tool-poisoning-attacks (E24) |
| Trail of Bits "line jumping" (Apr 2025); "sorry state of skill distribution" (Jun 2026) | MCP servers can manipulate model behaviour without ever being invoked; every tested skill scanner was bypassed | https://blog.trailofbits.com/2025/04/21/jumping-the-line-how-mcp-servers-can-attack-you-before-you-ever-use-them/ (E25) , https://blog.trailofbits.com/2026/06/03/the-sorry-state-of-skill-distribution/ |
| Skill-Inject (arXiv 2602.20156); CSA SKILL.md context-poisoning note (May 2026) | Contextual injections "succeed at substantial rates across nearly all configurations" | https://arxiv.org/abs/2602.20156 (E26) |
| Vendor scanning holes | Claude scanning doesn't cover API /v1/skills uploads or CMEK/ZDR orgs; skills.sh "cannot guarantee the quality or security of every skill" | https://platform.claude.com/docs/en/agents-and-tools/agent-skills/enterprise (E03) , https://www.skills.sh/docs (E01) |
| Scanner stance | Cisco skill-scanner (SARIF output): "Human review remains essential" | https://cisco-ai-defense.github.io/docs/skill-scanner (E40) |

**Scans the MVP must run:** secrets; prompt-injection patterns; hidden Unicode/ANSI text; scripts and network calls; unpinned dependencies; allowed-tools diff against the previous version. Output SARIF. Block on failure, with an admin override only with a written justification. Pin by content hash and re-scan and re-review every version.

### Non-negotiables
1. Never trust a scanner alone (2026 research shows they can be bypassed). Combine curation, pinning, human review and least privilege.
2. Treat every submitted skill and script as untrusted code.
3. Contributors cannot self-publish. Approval and publishing are separate rights.
4. Approved versions are immutable and pinned. Updates go through the gate again.
5. Quarantine works instantly: blocked from search and download, and the CLI warns anyone who has it installed.
6. External or public skills come in only through the same gate, ideally from a curated upstream mirror.
7. Map controls to OWASP LLM Top 10, OWASP AISVS and NIST AI RMF for the security review.

---

## 6. Roles

| Role | Can | Cannot |
|---|---|---|
| **Consumer** (every employee) | Browse, install, rate, review, report, suggest edits | See restricted skills outside their groups |
| **Author** | Create drafts, submit versions, reply to feedback | Approve or publish their own work |
| **Owner** (author or team) | Maintain, deprecate, transfer ownership, request revocation | Bypass the gate |
| **Domain reviewer** | Approve or reject correctness for their domain | Approve security |
| **Security reviewer** | Review capabilities, scans, data handling; quarantine | Edit content |
| **Publisher** | Final approval for a reviewed hash | Author and approve the same skill |
| **Hub admin** | Configure the platform, categories, policies | Approve content routinely |
| **Auditor** | Read the audit evidence | Change anything |
| **Champion** (per department) | Run office hours, curate starter packs | Nothing beyond their role |

---

## 7. Step-by-step rollout

### Phase 0: personal prototype (no IT needed, 1-2 weeks)
*Goal: prove the idea with your own skills, on your own machine, inside acceptable-use policy.*
1. **Read your firm's AI acceptable-use, data-classification and open-source policies.** Write down what is allowed (which AI tools, which data).
2. **Write 3-5 skills from your own daily work** in plain SKILL.md. Use **no confidential data** inside the skills: no customer names, credentials or internal URLs.
3. **Make a local catalog:** a folder (or a private repo in your *existing* team Git space) with `skills/<name>/SKILL.md`, a README index, and a `.well-known/agent-skills/index.json`.
4. **Install them with the open CLI:** `npx skills add ./skills` or from the Git URL. Check that they load in the AI tools you're allowed to use.
5. **Add a basic local gate:** a lint script (frontmatter, size, no binaries), a secret scan (gitleaks/trufflehog if allowed) and a simple injection-pattern check. Run it before every commit.
6. **Measure:** time per task before and after, for 2 weeks. That number is your pitch.
7. **Mock the portal** (optional): a static HTML catalog generated from the repo. Run it on localhost only.

**Exit criteria:** 3+ skills you use weekly, a measured time saving, and a one-page write-up.

### Phase 1: pilot team (manager approval, 4 weeks for the MVP test, up to 6 weeks)
*Reconciled no-admin pilot path (playbook v0.1 + Scrapy §4).* The pilot stays **Git-repo-only and read-only for consumers**: no server, no new data store, no new SaaS, no new app registration. Identity is the existing Git SSO, and the audit trail is the Git audit log. Consumers can browse and install from the repo, and nothing is written back except PRs and issues. Skills carry only Internal or Public data classes. Optionally, expose the repo as a Claude Code / Copilot plugin marketplace (`marketplace.json` in the Git repo). Scanning runs in CI (e.g. Cisco skill-scanner or mcp-scan, if the firm allows them).
1. Get your **manager's written OK** and a **named security contact** for a pilot with one team (10-30 people).
1a. **Seed 20 genuinely useful skills before inviting the team** (Scrapy recommends 20–30 before launch). Pull them from your Phase 0 skills plus skills volunteered by champions.
2. Host the repo in the **team's existing Git org** (a repo inside a space you already have rights to needs no new admin access). Protect main and add CODEOWNERS (you plus one reviewer).
3. **Contribution flow by PR:** a template, CONTRIBUTING.md and a PR checklist that mirrors the gate table. CI runs the lint, secret scan and injection checks (if CI is available to your team).
4. **Static catalog:** generate HTML from the repo and host it on an **already approved internal host** (internal Git Pages, wiki or SharePoint page). Access follows the host's existing SSO, so nobody needs a new app registration.
5. **Feedback:** use the Git host's issues and reactions, or an approved form, for ratings and "report a problem". Count outside contributions: PRs and issues from people outside the core team.
5a. Apply the **two-person rule** to any skill with scripts or tools: two reviewers must approve the merge.
6. Recruit **2-3 champions** and run weekly 30-minute office hours.
7. Track pilot metrics (section 9).

**MVP scope:** a Git-only catalog of **20 skills in one team for 4 weeks**, with PR approval, CI scanning, a static index or local CLI, and issues or reactions for feedback. Out of scope for the MVP: SSO app registration, server, restricted visibility, signing, MCP delivery.
**Stop/go criteria (end of week 4):**
- **GO** if at least **30% of the team installs at least 1 skill weekly**, **at least 3 contributors outside the core team** submit a skill, and there are zero security incidents. Continue the pilot to week 6 and prepare the Phase 2 package.
- **STOP or pivot** if **fewer than 30% install weekly**, or **fewer than 3 outside contributors** submit. Interview the team, fix the content or the friction (or change the team), and re-run once before asking IT for anything.
**Stretch exit criteria (week 6):** 20+ approved skills, 60%+ of pilot users installed at least one, average rating 4+, zero security incidents, a list of what you need from IT.
*Conflict note:* v0.1 said the pilot exit needs 15+ approved skills and 60% installed at least one; Scrapy's cheapest falsifying test is 20 skills and 30% weekly installers, with fewer than 3 outside contributors as a stop. Both are kept: 30% weekly / 3 outside contributors is the hard stop/go; 60% is the stretch goal.

### Phase 2: IT/security sign-off package (2-6 weeks, mostly waiting)
Send it to IT, security, data protection and legal/IP. Each item is a template to fill in:
1. **One-page proposal:** problem, pilot results, ask, cost, exit plan.
2. **Architecture and data-flow diagram** (section 4). State clearly: no prompt or content logging; skills hold no confidential data unless classified and restricted.
3. **Threat model:** malicious or compromised skill, prompt injection, secret leakage, over-privileged tools, insider publishing, typosquatting, stale skills. Map each to its control.
4. **IdP app registration request:** app name, OIDC redirect URIs (portal + CLI loopback), scopes (`openid profile email` + groups), group/app-role claims, the guest-deny rule, token lifetimes, SCIM or group sync.
5. **RBAC matrix and named reviewers** (section 6).
6. **DPIA / privacy screening:** which personal data is processed (name, email, usage counts) and for how long it's kept.
7. **Hosting choice:** internal platform, cloud tenant or the existing artifact store. Who operates it, backup and restore, RPO/RTO.
8. **Build vs buy recommendation** (section 3) with cost.
9. **RACI and support model.**
10. **Rollback/exit plan:** skills stay plain SKILL.md in Git, so turning the hub off loses nothing.

**Sign-off checklist (from Scrapy §4, merged with the package above)**
- [ ] Sponsor (manager) and a named security contact
- [ ] Scope: team, users, duration, success metrics (including the MVP stop/go)
- [ ] Hosting: existing approved Git host; no new SaaS; no data leaves the tenant
- [ ] Data classification: Internal/Public only; no secrets, PII or customer data in skills (CI secret scan enforced)
- [ ] Identity: existing Git SSO; no new app registration in phase 1. For the later OIDC app, use the IdP's admin consent workflow (in Entra, users often can't consent themselves; E28)
- [ ] Approval: CODEOWNERS reviewers; two-person rule for skills with scripts or tools
- [ ] Security scanning: tools and rules listed; failures block the merge
- [ ] Execution policy: skills with scripts flagged; allowed-tools reviewed
- [ ] Licence: OSS licences of the tooling recorded; skill contribution licence = internal
- [ ] Logging: Git audit log and CI logs retained N days
- [ ] DPIA screening answered (likely "not required" if no personal data); confirm with the DPO
- [ ] Vendor/security questionnaire ready if a SaaS option is chosen (SIG, CSA AI-CAIQ)
- [ ] Compliance expectations noted: EU AI Act Article 4 AI literacy covers deployers too (E27); relevant for onboarding content
- [ ] Exit plan: archive the repo; nothing to decommission
- [ ] Review date and go/no-go criteria

**Upgrade path after sign-off:** a sandbox tenant or dev subscription for an OIDC app registration through the admin consent workflow, then a self-hosted server (Phase 3).

**Exit criteria:** a signed gate decision (production, or internal pilot with conditions).

### Phase 3: platform build or procurement (6-12 weeks)
- **Buy:** configure SSO, roles, gate policies and an upstream mirror; import the pilot repo.
- **Build:** portal + API + registry + pipeline + CLI/MCP delivery as in section 4. Start with PostgreSQL full-text search; add semantic search later.
- Either way: test SSO denial cases (guest, leaver, wrong group), a tampered package, a deliberately unsafe skill, quarantine, and restore.

### Phase 4: firm-wide rollout (ongoing)
1. Launch department by department, each with a champion and a **starter pack** bundle.
2. Publish the landing page (`LANDING_PAGE.md`) and the three videos (`VIDEOS.md`).
3. Recognition: "skill of the month", author badges, credit in performance reviews (agree this with HR).
4. Quarterly hygiene: flag skills unused for 90 days or rated below 3, and ask the owner to fix or deprecate them.
5. Feed the zero-result searches back as a "wanted skills" board.

---

## 8. Feedback and improvement loop
1. A consumer installs a skill, uses it, then rates it (stars + "worked for me") and optionally reviews it.
2. "Report a problem" opens an issue for the owner. "Suggest an edit" opens a PR.
3. The owner releases a new version, which goes through the gate again (drift eval against the previous version).
4. Approval of the new version notifies everyone who installed the old one; `skills update` pulls it.
5. Forks: encourage contributing back. A fork needs a new name and its own owner.
6. Ranking blends evals, 30-day active installs, rating (Bayesian-averaged so 2 ratings don't beat 200) and freshness. Raters must have installed the skill.

### 8a. Adoption levers and failure modes (merged from Scrapy §3)
**Evidence**
- Spotify Backstage reports "voluntary 99%" internal adoption, but **the average Backstage adoption outside Spotify is about 10%**. The portal alone doesn't drive use; curated, useful content and paved roads do. (The New Stack, E32)
- Zalando Sunrise (Backstage) uses the **share of builders using the platform on weekdays, and weekly** as its main adoption metric. (https://engineering.zalando.com/posts/2023/08/sunrise-zalandos-developer-platform-based-on-backstage.html, E33)
- PayPal InnerSource: trusted committers were only 10% of the Checkout Platform team; after 6 months the team spent 0% of its time rewriting code and 10% reviewing submissions. (InfoQ, E34)
- BBVA: 83% weekly use and about 3,000 employee GPTs. Moderna mChat: adopted by more than 80% of employees. (E36, E37, vendor-reported)

**Levers to build in**
1. **Seed 20–30 genuinely useful skills before launch.** Empty catalogs die.
2. A **champions network** in each department, with "trusted reviewer" status (the InnerSource Trusted Committer pattern).
3. **Visible recognition:** author profile, install counts, "used by N teams", quarterly awards, and contribution credit that managers can see (the gig-marketplace points pattern, E35).
4. **Friction-free install:** one command or one click into the user's own agent.
5. **Feedback loop:** ratings plus "suggest an edit", which becomes a PR to the author.
6. **Measure weekly active installers** (the Zalando style), not page views.

**Failure modes**
| Failure mode | Signal | Counter |
|---|---|---|
| **The 10% plateau** / portal abandonment | Weekly active installers stall near 10% | Seed content, starter packs, champions, embed install into the tools people already use |
| "Crowded agent directories" without governance (Atlassian's own warning, E38) | Duplicates, low-quality entries | Gate, owner of record, duplicate detection, quarterly hygiene |
| Stale or duplicate skills (Tessl flags "Conflicts with review-checklist") | Unused more than 90 days | Deprecation flow, merge duplicates |
| Platform churn (custom GPT retirement, Copilot Extensions sunset, Smithery proxy shutdown) | Content stranded | Plain SKILL.md in the firm's Git; export adapters |
| Security incident from an unreviewed skill | Any incident | The gate, pinning, quarantine; a single incident can end the program |
| Shadow IT backlash | A hosted pilot that security sees as unsanctioned | Stay in approved Git and hosts; frame the hub as *reducing* shadow AI (59% of employees use unapproved tools; Gartner: more than 40% of orgs will have incidents from unauthorised AI by 2030; E29, E30) |

---

## 9. Metrics
| Metric | Pilot target | Firm-wide target |
|---|---|---|
| Employees with 1+ install | 60% of pilot | 30% in 6 months |
| Weekly active users | 40% of pilot | 15% |
| Approved skills | 15 | 200+ |
| Authors (published 1+) | 5 | 2% of staff |
| Submission-to-approval lead time | under 5 working days | under 3 working days |
| Average rating | 4.0+ | 4.0+ |
| Self-reported hours saved per user per month | 2+ | 2+ |
| Security incidents from published skills | 0 | 0 |
| Skills stale more than 90 days | n/a | under 15% |

---

## 10. Risks and mitigations
| Risk | Mitigation |
|---|---|
| Malicious or compromised skill | Human review, hash-pinned approval, least privilege, quarantine, curated upstream only |
| Confidential data leaking into skills | Secret/PII scan, data-classification field, restricted visibility, author training |
| IP ownership disputes | Clear policy: skills made at work belong to the firm. Licence field. Legal sign-off |
| Low adoption | Champions, starter packs, videos, install in one command, publish in 5 minutes |
| Review bottleneck | Domain reviewer pool, SLA, risk-first queue, low-risk fast lane (prompt-only skills with no tools) |
| Rating gaming | Only installers can rate, Bayesian averages, show eval and usage next to stars |
| Vendor lock-in | Plain SKILL.md in Git; generate vendor manifests from one source |
| Shadow skills from public sites | A sanctioned, faster internal path; block or warn on unmanaged installs where MDM allows |
| A champion leaves | Ownership transfer flow; every skill has 2 owners or a team owner |

---

## 11. What you can do **without admin rights** (checklist)
- [ ] Read the AI, data and open-source policies; note the allowed tools.
- [ ] Write 3-5 skills from your own work (no confidential data).
- [ ] Keep them in a repo in a Git space you already have, or locally.
- [ ] Install with `npx skills add` (if npm is allowed) or by copying the folder into your tool's skills folder.
- [ ] Add the local lint, secret and injection checks.
- [ ] Measure time saved for 2 weeks.
- [ ] Generate a static catalog page and share it on an **already approved** internal wiki or Pages host.
- [ ] Get your manager's OK for a 10-30 person pilot.
- [ ] Seed 20 useful skills before inviting the team.
- [ ] Recruit 2 champions and a second reviewer.
- [ ] Run the 4-week MVP test and apply the stop/go criteria (Phase 1).
- [ ] Complete the sign-off checklist (Phase 2).
- [ ] Fill in the sign-off package templates (Phase 2) and send them through the normal IT request channel.

**Don't, without written approval:** register OAuth apps, use personal cloud accounts for firm content, upload firm content to public registries (skills.sh, ClawHub) or external AI tools that aren't approved, or install skills from public marketplaces onto work machines.

---

## 11a. Research caveats (from Scrapy)
- Vendor features are taken from vendor docs; no trials or sign-ups were done (Tessl, Glean, Claude, Cursor, PromptHub), so nothing was tested hands-on. OSS star counts are as of 13 Dec 2026.
- Labels used by Scrapy: [V] vendor claim, [O] observed, [F] firsthand, [I] inference, [U] unknown. Many "gaps" are inferences.
- ScrapeGraphAI truncated its input to 14k characters and reported AgenticResourceRegistry SSO as "not stated", although the README lists SAML SSO/SCIM later. That feature is **unverified**.
- SkillsMP features are unknown (the scrape got a 403). Some pages were thin (Glean agent library, InnerSource Microsoft case). The Roadie State of Backstage 2025 PDF didn't convert with Docling (pdftotext was used instead).
- Reddit was not scraped. YouTube was metadata only. Community signal (HN, X, last30days) is low-to-moderate and useful for framing, not sizing.
- **Open unknowns:** Tessl pricing and self-host; per-seat prices for Glean, Gemini and ChatGPT Enterprise; Cursor marketplace versioning; whether Claude/Cursor catalogs expose ratings; Spotify Portal price; **no public case study of an internal SKILL.md program was found**.
- **Market sizing** for internal skill marketplaces: no credible public figure exists; treat it as unknown.
- Own research: the self-hosted Firecrawl failed on its one test scrape, so own-findings used WebSearch/WebFetch.

---

## 12. Open questions for the adopting firm
1. Which AI tools are approved today, and is a single-vendor built-in option acceptable?
2. Which IdP and Git host, and who owns app registration?
3. Is there a platform team or an existing artifact store or developer portal?
4. Who is the security reviewer pool, and what is the review SLA?
5. Does IP and HR policy allow recognition for authors?
6. Which data classifications may skills reference?

---
*Builds on: Agent Skills spec; the PayPal Skills Registry write-up (Oct 2026); Scrapy's market research (`research/scrapy-findings.md`, evidence ledger E01–E40); Trail of Bits (Jun 2026); vendor docs for Claude, Cursor, ChatGPT, Microsoft, Google, Glean, JFrog, Cloudsmith, Tessl and AWS. See `research/own-findings.md` for URLs.*

---

## CHANGELOG
- **v0.2 (13 Dec 2026, IST): merged Scrapy's findings.**
  - Landscape table: added Atlassian Rovo, iflytek/SkillHub, AgenticResourceRegistry, saker-ai/skillhub and a row for retired ChatGPT custom GPTs; refined the Claude, JFrog, Tessl and GitLab rows.
  - New §3a on platform shutdowns (custom GPTs 11 Dec 2026, Copilot Extensions 10 Nov 2025, Smithery proxy 31 Oct 2026) as the case for vendor neutrality.
  - New §3b: conflicts between own research and Scrapy, both claims kept.
  - New §3c: the 7 gaps we fill.
  - Architecture: the three install modes (Available / Default-on / Required).
  - New §5a: incidents and research with sources (Snyk 3,984 skills, Koi 341 malicious ClawHub skills, postmark-mcp, and others) and the MVP scan list.
  - New §8a: adoption levers (seed 20–30 skills) and failure modes (the 10% plateau).
  - Phase 1: reconciled the no-admin pilot (Git-only, read-only for consumers) and added the MVP scope with stop/go criteria (20 skills, one team, 4 weeks; stop if under 30% install weekly or fewer than 3 outside contributors).
  - Phase 2: added the sign-off checklist and the upgrade path.
  - New §11a: research caveats. Updated §1 stats wording and the §11 checklist.
- **v0.1 (13 Dec 2026, IST):** first draft from own research.
