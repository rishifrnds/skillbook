# skillbook: Synopsys internal skill-sharing playbook

*Version 0.6 (after three review rounds), 13 Dec 2026. Derived from `research/skill-marketplace/PLAYBOOK.md` v0.2 and narrowed by ADR-003: internal to Synopsys, nothing monetized. **Confirm** marks an assumption about Synopsys not yet checked with IT, security, legal, trade compliance or privacy. Review notes: `docs/reviews/round-1.md` to `round-3.md`.*

---

## 1. Goal

**Every Synopsys employee can find, install and improve a reviewed AI skill in minutes, so proven ways of working spread across teams and each task costs less time and fewer tokens.**

Outcomes, in priority order:
1. **Productivity:** fewer human turns and less time per repeated task.
2. **Token efficiency:** lower price-weighted token cost per completed task, net of the skill's own loading cost.
3. **Learning:** people pick up good AI practice from colleagues' skills.

The claim is **lower cost per completed task**, not lower total AI spend: better skills can raise total use.
Non-goals: revenue, external publishing, a public marketplace, building an AI model.

## 2. Why skills save tokens, and when they don't

A skill in the open Agent Skills format is a folder with `SKILL.md` (name, description, instructions) plus optional scripts and reference files. Agents that support the format load it in stages: only the name and description sit in context until needed; the body loads when the task matches; reference files load only when the body points to them; scripts run without their source entering context.

A skill **saves** tokens when it replaces pasted prompts, documents and retries. It **costs** tokens through its description (in context every session), mis-triggers (its body loading for an unrelated task) and duplicates. So the program measures net savings, installs **packs** rather than everything, sets a description budget per pack, and flags near-duplicates.

## 3. Preconditions and data rules

| Question | Why it matters | Who answers | Status |
|---|---|---|---|
| 1. Which AI tools are approved, which data classes may each see, which support Agent Skills, and which show per-session token usage? | Install targets, runtime data limits, measurability | IT / AI enablement | **Confirm** |
| 2. Is there already an internal AI program, prompt library or vendor org catalog? | Join it rather than duplicate it | AI enablement, intranet | **Confirm** |
| 3. Which Git host may hold work content; can a project owner set branch protection and run CI? | Source of truth and gate | IT | **Confirm** |
| 4. Data classes a skill may reference | Content rules | Security / data governance | **Confirm** |
| 5. Rule for customer, partner and foundry information and design data | Must never appear | Legal / security | **Confirm** |
| 6. Export-control treatment of EDA and IP know-how | Who may see which skills | Trade compliance | **Confirm** |
| 7. IP ownership and author recognition | Credit and incentives | Legal / HR | **Confirm** |
| 8. Usage data that may be collected; works-council consultation by country | Proof of value without monitoring individuals | Privacy | **Confirm** |
| 9. Approved secret scanner and dependency (SCA) scanner | Pilot gate | Security | **Confirm** |
| 10. Who can purge Git history and forks after a data finding | Incident response | Git host admin | **Confirm** |

**Lane A, open from day one: general work practice.** Writing, email, meetings, generic code review, general scripting, data handling with public tools, IT and admin how-tos.

**Lane B, opens on one written answer: public-standards engineering.** Skills built only from publicly available standards and open-source tools: SystemVerilog/UVM coding practice, Tcl, Python, Make, regex triage of synthetic logs, Git workflows. No Synopsys product commands or flows, no licensed documentation, no process, design or customer content; every technical claim traces to a public source named in `references/`. In Phase 1 step 2 ask trade compliance and security: *"May skills built solely from public standards and open-source documentation, with no Synopsys product, process or customer content, be shared with named pilot members without site restriction?"* On a written yes, Lane B opens (`domain: public-engineering`).

**Closed until Phase 2:** anything specific to an EDA product flow, product source or internal documentation, process/PDK/foundry data, semiconductor IP design detail, customer projects, or third-party licensed documentation. Opening product-flow skills is the main ask of Phase 2.

**Export control.** No skill that might need a site or nationality restriction is committed, in any branch, history or fork. If unsure, it stays out and the question goes to trade compliance. The pilot repo is visible only to named pilot members.

## 4. What a skill is here

| Type | Example (illustrative) | In pilot? |
|---|---|---|
| Instructions only | "Turn meeting notes into an action-item email" | Yes, under §7a |
| Instructions + references | "Review a Python change against the team's style guide" | Yes, under §7a |
| With scripts | "Summarise a synthetic or open-source tool log into the top recurring errors" | Only if: standard library only, or dependencies pinned with hashes and SCA-checked; no network; no install at runtime; no writes outside a stated output folder; no obfuscation; under 300 lines; approved by the security contact (CODEOWNER of `skills/*/scripts/`) plus one co-author |
| Pack | `packs/starter.txt`: up to 6 skills | Yes |

Format rule (ADR-001): the skill folder stays a plain Agent Skill; governance fields live in `registry/<name>.yaml`.

## 5. Architecture

### Phase 0–1: one Git repo, no servers
```
skillbook/
  skills/<name>/SKILL.md (+ references/, scripts/, tests/)
  registry/<name>.yaml
  packs/<pack>.txt           one skill name per line
  templates/skill/
  scripts/skillbook.py       one cross-platform Python file:
                             lint | catalog | install <pack> | verify | list-foreign
  CATALOG.md  CONTRIBUTING.md  INSTALL.md  revoked.txt
  measurements/pairs.csv  preconditions.md  RESULT.md
```

**Registry fields (pilot):** `owner`, `backup_owner`, `domain` (controlled list: writing, code review, scripting, data analysis, IT and admin, public-engineering; extend by PR), `verified` (tool, model, date of the last passing worked example), and four capability fields:
- `reads_untrusted_input: yes | no` (logs, PR text, third-party code, web pages)
- `touches_private_data: none | internal | customer`
- `outbound: none | files | network | mcp`
- `executes: no | scripts | shell`

Status is the Git state (§7a item 6). Phase 3 adds `team`, `bu`, `audience`, `data_class` and content-hash approval.

**Capability rule:** `touches_private_data: customer` is not allowed in the pilot. A skill with `reads_untrusted_input: yes` must have `outbound: none` and `executes: no`. The reviewer confirms each field against the body; lint fails if one is missing.

**Catalog:** `skillbook.py catalog` writes `CATALOG.md` (name, description, owner, domain, verified date, stale if over 90 days); the Git host renders it.

**Install:** clone the repo at a release tag and run `skillbook.py install <pack>`. It runs `verify` first, then copies the pack's skills into the tool's skills folder and records the tag. `verify` compares installed files byte for byte with that tag in the local clone and removes anything in `revoked.txt`. `list-foreign` shows skills in the tool's folders that did not come from skillbook and warns on name collisions. `INSTALL.md` holds the matrix: tool | supports Agent Skills? | user path | project path | shows token usage? | verified by and date. Only verified tools are in pilot scope. Skills from other sources follow company AI policy and are outside the pilot; ask the security contact if unsure.

**Token budget:** `skillbook.py lint` reports each description's token count and each pack's total. A pack over the budget set from Phase 0 overhead data needs a co-author's OK. Lint flags a new skill whose description shares most of its words with an existing one.

### Phase 3: only if the pilot passes
SSO portal, registry database (imports `registry/*.yaml`), visibility by IdP group (where site restrictions become possible), review queue, approval bound to content hash, install CLI, aggregate telemetry, optional MCP server and IDE integration. Prefer an approved vendor catalog or existing internal platform over a custom build if it meets §7.

## 6. Authoring standard

1. One job per skill.
2. The description says when to use it, in at most 2 sentences, naming a specific situation. "Always", "any task" or "every" fail lint: a broad description mis-triggers and costs tokens everywhere.
3. Body: numbered steps; long material goes in `references/` and is your own writing (short paraphrase plus link for anything else).
4. Deterministic work goes in scripts only under the §4 conditions.
5. One worked example: `tests/example-input` (synthetic, source stated) and `tests/expected.md` written as objective checks, scriptable where possible.
6. Fill in the capability fields honestly; `allowed-tools` may list only read-only tools.
7. Stay in an open lane (§3).
8. Owner and backup owner in the registry file.

A skill is **tested** when its worked example passes its checks in at least one verified tool, recorded in `verified`.

## 7. Governance

### 7a. Pilot gate

**Instructions are code.** The body, references, examples and frontmatter must not tell the agent to: install software or packages; download or fetch any URL; send data anywhere outside the approved AI tool; read files other than the input the user gives it; change permissions, settings, hooks or other skills; turn off confirmations; or hide any action from the user.

1. **`skillbook.py lint`** (all bytes of every file, frontmatter included): required frontmatter and registry fields; name and description length; bidirectional, zero-width and tag characters, ANSI escapes, non-ASCII in `name` and `description`; `allowed-tools` read-only; description token counts and pack totals; near-duplicate descriptions. It **flags for the reviewer** (not proof of safety): URLs and IPs; `curl`, `wget`, `Invoke-WebRequest`, `pip`, `npm`, `conda`, `git clone`; base64 or hex blobs over 200 characters; `~/.ssh`, `.env`, `.netrc`, `credentials`, `token`; "ignore previous", "do not tell", "without asking"; broad descriptions. Scanners can be bypassed (research §5a), so flags never replace the checklist.
2. **Secret scanner** (approved, **Confirm**). Phase 1 does not start without one or a written security-contact waiver.
3. **Reviewer checklist** in the PR template. Any "no" or "unsure" blocks the PR:
   - Subject is in an open lane; for Lane B, every technical claim traces to a public source in `references/`.
   - No customer, partner, foundry or project names or codenames; no chip, node or design identifiers.
   - No content copied from documents the author did not write.
   - Example inputs are synthetic and their source is stated.
   - No hostnames, paths, IPs, usernames, emails, tickets or license-server details.
   - No credentials, tokens or keys, even fake-looking ones.
   - Capability fields match the body and obey the capability rule; `allowed-tools` read-only.
   - No instruction from the "instructions are code" list.
   - The skill does not direct the agent to data the user's AI tool is not approved for.
   - I read every file in the folder, not just the diff.
4. **Repo settings** (**Confirm** a non-admin project owner can set them): main protected; one approving review from a CODEOWNER other than the author; stale approvals dismissed on new commits; no direct pushes; write access for the co-authors and the security contact, who are the CODEOWNERS (the security contact owns `skills/*/scripts/`); everyone else uses branches or forks.
5. **Checks:** if the Git host gives project owners CI runners, `skillbook.py lint` and the secret scanner run as a required check. Otherwise the reviewer (not the author) runs both, using `scripts/skillbook.py` from `origin/main` against the PR head (never the PR's own copy of the gate), and pastes the output into the review; an approval without that output is invalid. A pre-commit hook is a convenience, not a gate.
6. **Lifecycle is Git:** PR open = submitted; approving review = approved; merge = published; release tag = installable; `deprecated/` = retired; `revoked.txt` = removed from every install.
7. **Freshness:** lint warns when `verified` is over 90 days old; worked examples are re-run on any announced model or tool change. If an owner leaves and the backup does not take over within 30 days, the skill moves to `deprecated/`, and to `revoked.txt` if any capability is other than none/no.

### 7b. Platform gate (Phase 3 target)
Lifecycle `draft → submitted → scanned → in review → approved → published → deprecated | quarantined | revoked`; required fail-closed checks (structure, secrets and PII, dangerous commands, prompt injection, capability fields, licence); advisory checks (duplicates, risk score, token footprint, with-vs-without eval); approval bound to the content hash; two reviewers for any skill with a capability other than none/no.

### 7c. Incidents
1. Anyone may open an issue labelled `incident`, titled without the sensitive detail. A co-author acts within 1 working day.
2. Revoke: add name and commit to `revoked.txt` and remove the skill in a PR that any co-author or the security contact may approve and merge the same day; tag a release. The channel announces it; members re-run `skillbook.py install <pack>`, which verifies first.
3. A data or secret finding goes to the security contact the same day; the content is not reposted. Rotate any credential. Ask the Git host admin (§3 row 10) to purge history, forks and caches, and record that it was done.
4. Post-incident note: what got through, which control failed, the checklist change.

Findings are counted and reported, never penalised.

## 8. Roles

- **You (program lead):** runs Phase 0, prepares Phase 2.
- **Co-authors:** the 3–4 Phase 1 authors; also maintainers, CODEOWNERS and reviewers; one is the champion.
- **Security contact:** reviews scripts, receives findings, CODEOWNER of `skills/*/scripts/`.
- **Sponsor:** director or above; carries the Phase 2 package.
- **Members:** the invited pilot team; consumers who may also submit skills by PR.
From Phase 3, roles come from IdP groups.

## 9. Step-by-step rollout

### Phase 0: personal prototype (4 weeks, no admin rights)
*Applies from §7a: the lanes, "instructions are code", lint and the checklist (self-applied). Not yet: second reviewer, repo settings, incidents. Nothing is shared beyond you and the colleague who grades.*
**Outputs:** `preconditions.md`, tag `v0.1`, 3 skills with `tests/`, `measurements/pairs.csv`, `RESULT.md`.

0. **Preconditions** (week 1). Confirm in writing (email is enough) that your AI tool is approved, which data it may see, and whether it shows per-session token usage. Ask AI enablement or IT whether an internal AI program, prompt library or org catalog exists: if so, this playbook becomes a proposal to its owner. Confirm your Git space may hold work content visible to named colleagues. Record names and dates in `preconditions.md`. No approved tool that supports Agent Skills = stop and record the blocker.
1. **Kit** (weeks 1–2): `templates/skill/`, `skillbook.py lint` and `install`, the PR template with the §7a checklist, CODEOWNERS. Tag `v0.1`. (`catalog`, `verify` and `list-foreign` are due before Phase 1 week 0.)
2. **Pick 3 tasks** in Lane A that you do weekly, each with a synthetic input you can rerun.
3. **Pre-register** (week 1): write `tests/expected.md` as objective checks before any run; record tool, model and version. Save your current best prompt for each task in a text file: that is the baseline.
4. **Write** a skill for each task with the template and §6; add its registry file.
5. **Measure** (weeks 2–3), per task:
   - *Setup:* 8 pairs. New session every run, same input, same model; restart the set if the model changes. Use the tool's headless or JSON usage output where it has one.
   - *Order:* in each pair, one run pastes your saved prompt and one uses the skill; a coin flip decides which goes first.
   - *Record* in `measurements/pairs.csv`: task, pair, arm, order, input/output/cache-write/cache-read tokens, **price-weighted tokens** (each category × the vendor's published price for that model; note the price-sheet date), checks passed, human turns until all checks pass (cap 5). Mechanically checkable items are scored by script; judgement items go to a colleague who scores a shuffled set without knowing the arm. If the tool shows no token usage, record checks and turns only and make no token claim for that tool.
   - *Pass rule:* the skill wins on tokens if price-weighted tokens are lower in at least 7 of 8 pairs (sign test, p ≈ 0.035) with checks passed not lower. Report the median paired difference for tokens and for human turns.
   - *Overhead:* description tokens × sessions per week, plus the body tokens of every mis-trigger you notice in your own normal use during weeks 2–3. Net saving = per-use saving × uses per week − overhead.
   - Report every task started, including skills that did not help. `measurements/` holds only your own numbers, task IDs and dates: never transcripts, prompts, outputs or other people's data. Delete raw usage logs after `RESULT.md` is written.
6. **Write `RESULT.md`** (one page) in week 4.
**Exit:** for at least 2 skills, price-weighted tokens lower in at least 7 of 8 pairs, positive net saving, and checks passed not lower.

### Phase 1: one-team pilot (2–4 weeks set-up + week 0 + 4 weeks)
1. Manager's written OK, including about 2 hours a week for 3–4 co-authors.
2. With your manager, name the security contact (**Confirm** route) and ask a sponsor at director level or above who owns productivity or AI adoption; they must have accepted by week 4. Send §3 rows 4–10 and the Lane B question to their owners now; they take longest. No approved secret scanner or waiver = do not start.
3. Set the §7a item 4 repo settings; limit visibility to named pilot members. Choose a pilot team whose recurring work matches the open lanes.
4. **Week 0, seeding:** the co-authors write 15–20 skills in open lanes, each reviewed by another co-author under §7a. About one review per person per week; anything waiting over 5 working days is raised at office hours. Ship `packs/starter.txt` (up to 6 skills) within the pack budget.
5. Ship `CONTRIBUTING.md` (one page: §6, lanes, checklist), `INSTALL.md`, `CATALOG.md`, and a recorded 45-minute authoring session in week 1.
6. Invite the team (10–30 people). Fortnightly office hours; `incident` route announced.
7. **Measured evidence:** each co-author runs the §9 Phase 0 step 5 protocol on one seeded skill they did not write. Output: at least 3 more measured skills in `measurements/`.
8. **Pulse form** (privacy contact approves form, notice and retention first): anonymous, no sign-in capture or name fields; "Used a skill this week?" and "Minutes saved, estimate", plus optional free text with the notice "do not include names or customer information". Report team totals only, and only with at least 5 responses. No per-person figures to anyone. Delete raw responses at the end of Phase 2. Members in countries where consultation is unresolved do not get the form.
9. **Stop/go at week 4.** **Go** if all hold:
   - "Used" answers ÷ people sent the form ≥30% in 2 of the last 3 weeks, with ≥50% response rate.
   - At least 3 merged skill or improvement PRs from members who are not co-authors.
   - At least 4 measured skills (Phase 0 + 1) pass the 7-of-8 test with positive net saving.
   - Every reported finding was contained within 2 working days, none reaching anyone outside the pilot.
   - The sponsor has accepted.
   Else: rerun weeks 1–4 once with the fixes; a second miss means stop and share the results internally.

### Phase 2: sign-off (6–12 weeks; owner: sponsor, prepared by you)
Package for IT, security, legal, trade compliance and privacy: measured token and human-turn results, adoption counts (self-reported, labelled as such), architecture, threat model (instructions as code, capability rule, incidents), data rules and the request to open product-flow skills, export-control proposal (visibility by IdP group), privacy screening or DPIA for any telemetry, hosting, use-existing-vs-build choice, support model, exit plan (skills stay plain SKILL.md in Git).

### Phase 3: platform (6–12 weeks)
Adopt an approved catalog or build §5 Phase 3. Test access denial, a tampered skill, a revoked skill on an installed machine, and restore. Migrate `registry/*.yaml` and `packs/`.

### Phase 4: company rollout (ongoing)
Business unit by business unit, each with a champion who curates packs within the pack budget and reviews duplicates in their domains monthly. One shared catalog with domain filters. Quarterly hygiene: skills unused for 90 days, or with low catalog ratings once Phase 3 adds ratings, get fixed or deprecated.

## 10. Internal launch plan

| Function | Phase 0–1 | Phase 4 |
|---|---|---|
| Comms | Pilot channel; weekly note: merged skills, pulse totals (≥5 responses), measured results as they land | Company channel, newsletter, town-hall slot |
| Distribution | Git repo, `CATALOG.md`, `skillbook.py install <pack>`, install matrix | Platform catalog, BU packs, IDE integration |
| Analytics | `measurements/pairs.csv`, anonymous pulse form, PR history | Aggregate telemetry by team after privacy review; no individual dashboards |
| Enablement | Template, one-page guide, recorded session, office hours | Videos, skill-a-thon, champion network, recognition (HR to agree) |
| Stakeholder buy-in | Manager, security contact, sponsor, §3 owners | BU leaders, IT, security, legal, trade compliance, privacy sign-off |

## 11. Metrics

| Metric | Source | Pilot target | Company target (12 months) |
|---|---|---|---|
| Weekly users | Anonymous pulse ("used" ÷ sent); aggregate telemetry later | ≥30% in 2 of 3 weeks | 15% of staff |
| Skills new or improved after seeding | Merged PRs after week 0 | ≥5 | 300 published |
| Contributors who are not co-authors | PR history | ≥3 | 2% of staff |
| Skills passing the token test | `measurements/pairs.csv` | ≥4 (Phase 0 + 1) | ≥10 sampled skills, measured by someone other than the author |
| Measured skills ÷ published | `measurements/` | ≥6 of about 20 | ≥25% |
| Human turns per task (productivity proxy) | Paired runs | median reported | median reported |
| Estimated net tokens saved per month | Σ(per-use saving × invocations from telemetry or vendor admin console, **Confirm**) − Σ(description overhead × sessions) | n/a | reported next to total AI spend |
| Self-reported minutes saved | Pulse (estimate; never gating) | reported | reported |
| Review lead time | PR timestamps | < 5 working days | < 3 |
| Findings contained | `incident` issues | 100% within 2 working days | 100% |

Self-reports overstate AI time savings (METR's 2025 randomized study of experienced developers found they felt faster while measured slower), so only measured results support claims.

## 12. Risks

| Risk | Mitigation |
|---|---|
| An existing internal program is duplicated | Phase 0 step 0 |
| Pilot proves safety but not value | Lane B, measured evidence in Phase 1, token test in the go criteria |
| Confidential, customer or licensed content | Lanes, synthetic examples, reviewer checklist, secret scan |
| Export-controlled content visible too widely | Never committed; pilot repo limited to members; IdP-group visibility in Phase 3 |
| Malicious or careless instructions | Instructions treated as code, lint flags, read-only `allowed-tools`, capability rule |
| Prompt injection through untrusted input | Capability rule |
| Tampered or shadowing skills on a laptop | Install from a tag, `verify` before every install, `list-foreign` |
| Finding not contained | §7c, revocation release, purge route |
| Monitoring concerns | Anonymous aggregate pulse, retention limit, works-council check |
| Inflated benefit claims | Paired randomized runs, price-weighted, net of overhead, blind or scripted grading |
| Token cost rises from installed skills | Packs, description budget, near-duplicate flag, mis-trigger accounting |
| Tooling burden on part-time co-authors | One script, slim registry, Git as the lifecycle |
| Stale or orphaned skills | 90-day `verified` rule, 30-day orphan rule |
| Approvals take months | §3 questions sent in Phase 1 step 2, before week 0 |

## Changelog
- **v0.6** — Round 3 (goal fit and simplicity): one `skillbook.py` instead of four scripts; install pins a release tag and verifies against Git (local manifest dropped); registry cut to owner, backup, domain, `verified` and capability fields; Lane B public-standards engineering opens on one written answer; packs with a description token budget and near-duplicate flag; Phase 1 co-authors measure 3 more skills and the go criteria include the token test; price-weighted tokens, mis-trigger overhead, no-usage-data fallback; human turns replace the minutes diary; scripted grading first; roles defined; repo write access matches CODEOWNERS; sequencing fixes (sponsor by week 4, rows 4–10 sent before week 0, 90-day freshness everywhere, "rerun once" defined, pulse denominator = people sent the form); policy-overreach on other skill sources removed.
- **v0.5** — Round 2 (security, data, privacy, measurement): instructions as code; capability fields; repo settings; export control by never committing; allowlist and checklist; incidents; anonymous pulse; paired randomized token protocol.
- **v0.4** — Round 1 (feasibility): preconditions; measurement protocol; stop/go from sources you control; install matrix; pilot vs platform gate; registry files; seeding week; sponsor step.
- **v0.3** — First Synopsys-specific draft from v0.2.
