# skillbook: Synopsys internal skill-sharing playbook

*Version 0.5 (after review rounds 1–2), 13 Dec 2026. Derived from `research/skill-marketplace/PLAYBOOK.md` v0.2 and narrowed by ADR-003: internal to Synopsys, nothing monetized. **Confirm** marks an assumption about Synopsys not yet checked with IT, security, legal, trade compliance or privacy. Review notes: `docs/reviews/`.*

---

## 1. Goal

**Every Synopsys employee can find, install and improve a reviewed AI skill in minutes, so proven ways of working spread across teams and each task costs fewer hours and fewer tokens.**

Outcomes, in priority order:
1. **Productivity:** time saved on repeated tasks.
2. **Token efficiency:** fewer tokens per completed task, net of the skill's own loading cost.
3. **Learning:** people pick up good AI practice from colleagues' skills.

Non-goals: revenue, external publishing, a public marketplace, building an AI model.

## 2. Why skills save tokens, and when they don't

A skill in the open Agent Skills format is a folder with `SKILL.md` (name, description, instructions) plus optional scripts and reference files. Agents that support the format load it in stages: only the name and description sit in context until needed; the body loads when the task matches; reference files load only when the body points to them; scripts run without their source entering context.

A skill saves tokens when it replaces pasted prompts, documents and retries. It costs tokens because its description is in context in every session, used or not. So the program reports **net** savings (§9 Phase 0 step 4b) and favours starter packs over "install everything".

## 3. Preconditions and data rules

| Question | Why it matters | Who answers | Status |
|---|---|---|---|
| 1. Which AI tools are approved for internal work, which data classes may each see, and which support Agent Skills? | Install targets and runtime data limits | IT / AI enablement | **Confirm** |
| 2. Is there already an internal AI program, prompt library or vendor org catalog? | Join it rather than duplicate it | AI enablement, intranet | **Confirm** |
| 3. Which Git host may hold work content, and can a project owner set branch protection? | Source of truth and gate | IT | **Confirm** |
| 4. Data classes a skill may reference | Content rules | Security / data governance | **Confirm** |
| 5. Rule for customer, partner and foundry information and design data | Must never appear | Legal / security | **Confirm** |
| 6. Export-control treatment of EDA and IP know-how | Decides who may see which skills | Trade compliance | **Confirm** |
| 7. IP ownership and author recognition | Credit and incentives | Legal / HR | **Confirm** |
| 8. Usage data that may be collected; works-council or employee-representative consultation by country | Proof of value without monitoring individuals | Privacy | **Confirm** |
| 9. Approved secret scanner and dependency (SCA) scanner | Pilot gate | Security | **Confirm** |
| 10. Who can purge Git history and forks after a data finding | Incident response | Git host admin | **Confirm** |

**Pilot allowlist (until rows 4–6 are answered in writing).** Accepted subjects: writing, email, meetings, generic code review, general scripting, data handling with public tools, IT and admin how-tos. Not accepted: anything specific to an EDA product flow, product source or internal documentation, process/PDK/foundry data, semiconductor IP design detail, customer projects, or third-party licensed documentation. Widening the list needs a written answer from the owner of the relevant row. Widening it to engineering flows is the main goal of Phase 2.

**Export control.** No skill that might need a site or nationality restriction is committed, in any branch, history or fork. If unsure, it stays out and the question goes to trade compliance (**Confirm** route). The pilot repo is visible only to named pilot members.

## 4. What a skill is here

| Type | Example (illustrative) | In pilot? |
|---|---|---|
| Instructions only | "Turn meeting notes into an action-item email" | Yes, under §7a |
| Instructions + reference files | "Review a code change against the team's coding standard" | Yes, under §7a |
| With scripts | "Summarise a long log file into the top recurring errors" | Only if: standard library only, or dependencies pinned with hashes and checked by the approved SCA tool; no network; no install at runtime; no writes outside a stated output folder; no obfuscation; under 300 lines; two reviewers including the security contact; any script change re-enters review |
| Starter pack | "New-hire pack for team X" | Phase 4 |

Format rule (ADR-001): the skill folder stays a plain Agent Skill; governance fields live in the registry file (§5).

## 5. Architecture

### Phase 0–1: one Git repo, no servers
```
skillbook/
  skills/<name>/SKILL.md (+ references/, scripts/, tests/)
  registry/<name>.yaml
  templates/skill/
  scripts/lint.py           structure, registry, capability fields, risky-pattern flags, all-bytes Unicode
  scripts/build_catalog.py  writes CATALOG.md
  scripts/install.(sh|ps1)  installs the approved commit, writes a hash manifest, --verify, --list-foreign
  CATALOG.md  CONTRIBUTING.md  INSTALL.md  revoked.txt  measurements/
```

**Registry file fields:** `owner`, `backup_owner`, `team`, `bu`, `domain` (controlled list: code review, writing, data analysis, scripting, IT and admin; extend by PR), `audience`, `data_class`, `tools_verified`, `last_verified`, `verified_model`, `status`, `approved_commit`, and four capability fields:
- `reads_untrusted_input: yes | no` (logs, PR text, third-party code, web pages)
- `touches_private_data: none | internal | customer`
- `outbound: none | files | network | mcp`
- `executes: no | scripts | shell`

**Capability rule:** `touches_private_data: customer` is not allowed in the pilot. A skill with `reads_untrusted_input: yes` must have `outbound: none` and `executes: no`. The reviewer confirms each field against the body; lint fails if one is missing.

**Catalog:** `CATALOG.md`, generated and rendered by the Git host. Skills with `last_verified` older than 120 days show as stale.

**Install:** clone the repo and run the install script, which copies only the commit in `approved_commit`, records a SHA-256 per file in `~/.skillbook/manifest.json`, removes anything listed in `revoked.txt` on `--verify`, and lists skills from other sources with `--list-foreign`. `INSTALL.md` holds the matrix: tool | supports Agent Skills? | user path | project path | verified by and date. Only verified tools are in pilot scope. Third-party installers such as `npx skills` wait for a security OK. Pilot members install AI skills only from skillbook; anything else needs a security-contact OK recorded in an issue.

### Phase 3: only if the pilot passes
SSO portal, registry database (imports `registry/*.yaml`), visibility enforced by IdP groups (this is where site restrictions become possible), review queue, approval bound to content hash, install CLI, aggregate telemetry, optional MCP server. Prefer an approved vendor catalog or existing internal platform over a custom build if it meets §7.

## 6. Authoring standard

1. One job per skill.
2. The description says when to use it, in at most 2 sentences, and names a specific situation. Words like "always", "any task" or "every" fail lint: a broad description takes over unrelated sessions and costs tokens everywhere.
3. Body: numbered steps; long material goes in `references/` and is your own writing (short paraphrase plus link for anything else).
4. Deterministic work goes in scripts only under the §4 conditions.
5. One worked example: `tests/example-input` (synthetic, written for the skill, source stated) and `tests/expected.md` written as objective checks.
6. Fill in the capability fields honestly; `allowed-tools` may list only read-only tools.
7. Follow the pilot allowlist (§3).
8. Owner and backup owner in the registry file.

A skill is **tested** when its worked example passes its checks in at least one verified tool, recorded with tool, model and date.

## 7. Governance

### 7a. Pilot gate (Phase 0–1)

**Instructions are code.** The body, references, examples and frontmatter must not tell the agent to: install software or packages; download or fetch any URL; send data anywhere outside the approved AI tool; read files other than the input the user gives it; change permissions, settings, hooks or other skills; turn off confirmations; or hide any action from the user.

1. **`lint.py`** (all bytes of every file, frontmatter included): required frontmatter and registry fields; name and description length; bidirectional, zero-width and tag characters, ANSI escapes, non-ASCII in `name` and `description`; `allowed-tools` read-only. It **flags for the reviewer** (not proof of safety): URLs and IPs; `curl`, `wget`, `Invoke-WebRequest`, `pip`, `npm`, `conda`, `git clone`; base64 or hex blobs over 200 characters; `~/.ssh`, `.env`, `.netrc`, `credentials`, `token`; "ignore previous", "do not tell", "without asking"; broad descriptions. Scanners can be bypassed (research §5a), so flags never replace the checklist.
2. **Secret scanner** (approved, **Confirm**). Phase 1 does not start without one or a written security-contact waiver.
3. **Reviewer checklist** in the PR template. Any "no" or "unsure" blocks the PR:
   - Subject is on the pilot allowlist.
   - No customer, partner, foundry or project names or codenames; no chip, node or design identifiers.
   - No content copied from documents the author did not write.
   - Example inputs are synthetic and their source is stated.
   - No hostnames, paths, IPs, usernames, emails, tickets or license-server details.
   - No credentials, tokens or keys, even fake-looking ones.
   - Capability fields match the body and obey the capability rule; `allowed-tools` read-only.
   - No instruction from the "instructions are code" list.
   - The skill does not direct the agent to data the user's AI tool is not approved for.
   - I read every file in the folder, not just the diff.
4. **Repo settings** (**Confirm** a non-admin project owner can set them): main protected; one approving review from a CODEOWNER other than the author; stale approvals dismissed on new commits; no direct pushes; write access for 2–3 maintainers; everyone else uses branches or forks.
5. **Checks run by the reviewer.** Without CI, the reviewer (not the author) runs `lint.py` and the secret scanner on the PR head commit and pastes the output into the review. An approval without that output is invalid. A pre-commit hook is a convenience, not a gate.
6. **Lifecycle is Git:** PR open = submitted; approving review = approved; merge = published; `deprecated/` = retired; `revoked.txt` = must be removed from every install.
7. **Freshness:** lint warns when `last_verified` is over 90 days; the worked example is re-run on any announced model or tool change. If an owner leaves and the backup does not take over within 30 days, the skill moves to `deprecated/`, and to `revoked.txt` if it has any capability other than none/no.

### 7b. Platform gate (Phase 3 target)
Lifecycle `draft → submitted → scanned → in review → approved → published → deprecated | quarantined | revoked`; required fail-closed checks (structure, secrets and PII, dangerous commands, prompt injection, capability fields, licence); advisory checks (duplicates, risk score, token footprint, with-vs-without eval); approval bound to the content hash; two reviewers for any skill with a capability other than none/no.

### 7c. Incidents
1. Anyone may open an issue labelled `incident`, titled without the sensitive detail. The champion acts within 1 working day.
2. Revoke: add name and commit to `revoked.txt` and remove the skill in a fast-track PR (one approval). Pilot members run `install --verify` weekly; the channel announces revocations.
3. A data or secret finding goes to the security contact the same day; the content is not reposted. Rotate any credential. Ask the Git host admin (§3 row 10) to purge history, forks and caches, and record that it was done.
4. Post-incident note: what got through, which control failed, the checklist change.

Findings are counted and reported, never penalised.

## 8. Roles

Consumer, author, owner, reviewer, security contact, champion, sponsor, maintainer (repo write access). In the pilot, roles come from CODEOWNERS and repo permissions; from Phase 3, from IdP groups.

## 9. Step-by-step rollout

### Phase 0: personal prototype (3–4 weeks, no admin rights)
0. **Preconditions** (week 1). Confirm in writing (email is enough) that your AI tool is approved and which data it may see. Ask AI enablement or IT whether an internal AI program, prompt library or org catalog exists: if so, this playbook becomes a proposal to its owner. Confirm your Git space may hold work content visible to named colleagues. Output: `preconditions.md` with names and dates. No approved tool that supports Agent Skills = stop and record the blocker.
1. Pick 3–5 recurring tasks on the pilot allowlist, each with a synthetic input you can rerun.
2. **Pre-register** (week 1): write `tests/expected.md` as objective checks before any run; record tool, model and version. Save your current best prompt for each task in a text file: that is the baseline, not "no instructions at all".
3. Write a skill for each task using `templates/skill/` and §6; add `registry/<name>.yaml`.
4. **Measure** (weeks 2–3), per task:
   - (a) **Tokens:** 8 paired runs. Each pair = one run with your saved prompt pasted, one with the skill; order inside each pair set by coin flip. New session every run, same input, same model (restart the set if the model changes). Use the tool's headless or JSON usage output where it has one (**Confirm**). Count input, output, cache reads and cache writes. The skill wins if it uses fewer tokens in at least 7 of 8 pairs (sign test, p ≈ 0.035) with no drop in checks passed. Report the median paired difference.
   - (b) **Overhead:** description tokens × sessions per week for each person who installs it. Net saving = per-use saving × uses per week − overhead. Report net.
   - (c) **Minutes:** do not time reruns of the same input. Log real occurrences for 2 weeks with start and end timestamps, alternating: odd occurrences with the saved prompt, even with the skill. Indicative only.
   - (d) **Grading:** a colleague scores a shuffled set of outputs against `expected.md` without knowing which arm made each.
   - (e) Report every task started, including skills that did not help.
   - `measurements/` holds only your own runs as numbers, task IDs and dates: never transcripts, prompts, outputs or other people's data. Delete raw usage logs after the result page is written.
5. Write a one-page result.
**Exit:** for at least 2 skills, fewer tokens in at least 7 of 8 pairs, positive net saving, and checks passed not lower. Minutes are reported, not gating.

### Phase 1: one-team pilot (week 0 + 4 weeks, manager approval)
1. Manager's written OK, including about 2 hours a week for 3–4 co-authors.
2. With your manager, name the security contact (**Confirm** route) and a sponsor at director level or above who owns productivity or AI adoption. Ask the sponsor for 30 minutes in weeks 2 and 4 and to carry the Phase 2 package. Send §3 rows 4–8 to their owners now; they take longest. No approved secret scanner or waiver = do not start.
3. Set the repo settings in §7a item 4; limit visibility to named pilot members.
4. **Week 0, seeding:** you and the co-authors write 15–20 allowlisted skills, each reviewed by another co-author under §7a. Reviewer pool = co-authors, about one review per person per week; anything waiting over 5 working days is raised at office hours.
5. Ship `templates/skill/`, `CONTRIBUTING.md` (one page: §6, allowlist, checklist), `INSTALL.md`, and a recorded 45-minute authoring session in week 1.
6. Invite the team (10–30 people). One champion (a co-author); fortnightly office hours; `incident` route announced.
7. **Pulse form** (privacy contact approves form, notice and retention first): anonymous, no sign-in capture or name fields; questions "Used a skill this week?" and "Minutes saved, estimate", plus optional free text with the notice "do not include names or customer information". Response rate = responses ÷ invitees. Report team totals only, and only with ≥5 responses. No per-person figures to anyone. Delete raw responses at the end of Phase 2. Members in countries where consultation is unresolved do not get the form.
8. **Stop/go at week 4:**
   - **Go** if ≥30% answer "used" in 2 of the last 3 weeks with ≥50% response rate; ≥3 merged skill or improvement PRs from members other than the core authors; and every reported finding was contained within 2 working days with none reaching anyone outside the pilot.
   - Else: interview 5 people, fix, rerun once. No sponsor by week 4 = no Phase 2; share the results internally and stop.

### Phase 2: sign-off (6–12 weeks; owner: sponsor, prepared by you)
Package for IT, security, legal, trade compliance and privacy: Phase 0–1 results (measured, not self-reported), architecture, threat model (instructions as code, capability rule, incidents), data rules and the request to widen the allowlist to engineering flows, export-control proposal (visibility by IdP group), privacy screening or DPIA for any telemetry, hosting, use-existing-vs-build choice, support model, exit plan (skills stay plain SKILL.md in Git).

### Phase 3: platform (6–12 weeks)
Adopt an approved catalog or build §5 Phase 3. Test access denial, a tampered skill, a revoked skill on an installed machine, and restore. Migrate `registry/*.yaml`.

### Phase 4: company rollout (ongoing)
Business unit by business unit, each with a champion who curates a starter pack and reviews duplicates in their domains monthly. One shared catalog with domain filters. Quarterly hygiene: skills unused for 90 days or rated below 3 get fixed or deprecated.

## 10. Internal launch plan

| Function | Phase 0–1 | Phase 4 |
|---|---|---|
| Comms | Pilot channel; weekly note with measured results | Company channel, newsletter, town-hall slot |
| Distribution | Git repo, `CATALOG.md`, install script, install matrix | Platform catalog, starter packs, IDE integration |
| Analytics | Anonymous pulse form, `measurements/`, PR history | Aggregate telemetry by team after privacy review; no individual dashboards |
| Enablement | Template, one-page guide, recorded session, office hours | Videos, skill-a-thon, champion network, recognition (HR to agree) |
| Stakeholder buy-in | Manager, security contact, sponsor, §3 owners | BU leaders, IT, security, legal, trade compliance, privacy sign-off |

## 11. Metrics

| Metric | Source | Pilot target | Company target (12 months) |
|---|---|---|---|
| Weekly users | Anonymous pulse form (pilot); aggregate telemetry (later) | ≥30% in 2 of 3 weeks | 15% of staff |
| Published skills | Merged PRs | 20 | 300 |
| Contributors beyond core authors | PR history | ≥3 | 2% of staff |
| Net token reduction per task | Paired-run protocol (§9 Phase 0 step 4) | ≥2 skills pass the 7-of-8 test | ≥10 sampled skills measured by someone other than the author |
| Measured skills ÷ published skills | `measurements/` | all Phase 0 skills | ≥25% |
| Self-reported minutes saved | Pulse form (estimate; not used for go/no-go) | reported | reported |
| Review lead time | PR timestamps | < 5 working days | < 3 |
| Findings contained | `incident` issues | 100% within 2 working days | 100% |

Self-reports are known to overstate AI time savings (METR's 2025 randomized study of experienced developers found they felt faster while measured slower), so only measured results support claims.

## 12. Risks

| Risk | Mitigation |
|---|---|
| An existing internal program is duplicated | Phase 0 step 0 |
| Confidential, customer or licensed content in a skill | Pilot allowlist, synthetic examples, reviewer checklist, secret scan |
| Export-controlled content visible too widely | Never committed; pilot repo limited to members; IdP-group visibility in Phase 3 |
| Malicious or careless instructions | Instructions treated as code, lint flags, read-only `allowed-tools`, capability rule |
| Prompt injection through untrusted input | Capability rule: untrusted input means no outbound and no execution |
| Tampered or shadowing skills on a laptop | Pinned install, hash manifest, `--verify`, `--list-foreign` |
| Finding not contained | §7c incident path, revocation, purge route |
| Monitoring concerns | Anonymous aggregate pulse form, retention limit, works-council check |
| Inflated benefit claims | Paired randomized measurement, net of overhead, blind grading |
| Stale or orphaned skills | `last_verified`, 90/120-day rule, 30-day orphan rule |
| Review bottleneck | Co-author reviewer pool, 5-day escalation |
| Token cost rises from too many installed skills | Net overhead measured, narrow descriptions, starter packs |
| Approvals take months | §3 questions sent in Phase 1 week 1 |

## Changelog
- **v0.5** — Round 2 (security, data, privacy, measurement): instructions treated as code with forbidden list and lint flags; capability fields and rule; repo settings, reviewer-run checks, pinned install with hash manifest; export control handled by never committing and limiting repo visibility (`site_restriction` dropped until Phase 3); pilot subject allowlist and yes/no reviewer checklist; script conditions; §7c incidents; anonymous aggregate pulse form; paired randomized token protocol with sign test, net overhead and blind grading; freshness and orphan rules.
- **v0.4** — Round 1 (feasibility): preconditions step; measurement protocol; stop/go from sources you control; install matrix and copy script; pilot vs platform gate; registry YAML; `CATALOG.md`; seeding week; sponsor step; author template.
- **v0.3** — First Synopsys-specific draft from v0.2.
