<!--
Append-only Architecture Decision Record (ADR). Never edit past entries.
Full rules (including the concrete ADR trigger test): see STATE_RULES.md.

Numbering is monotonic across the entire project lifetime (no reset on
rotation). To change a decision, add a new ADR with `supersedes: ADR-NNN`
and update the old ADR's Status to `superseded-by-ADR-MMM`.
-->

# DECISIONS

## [ADR-001] Skills stay plain Agent Skills (SKILL.md) in Git; governance lives in a separate registry record
- Date: 2026-12-13
- Status: accepted
- Context: The research (PLAYBOOK §2, §3a) shows vendor catalogs lock skills to one agent and that platforms are being retired (ChatGPT custom GPTs 11 Dec 2026, Copilot Extensions, Smithery proxy). The product's core promise is portability.
- Decision: The skill payload is a plain Agent Skills folder (SKILL.md + optional scripts/references/assets/evals). Owner, visibility, classification, ratings and approval state live in a registry record or `skill.meta.yaml` kept outside the payload. Git is the source of truth.
- Alternatives considered:
  - Proprietary skill format with embedded metadata — rejected: breaks portability and the anti-lock-in pitch.
  - Database as source of truth — rejected for Phase 0/1: needs a server and admin rights.
- Consequences: Every tool-specific manifest (Claude marketplace.json, Cursor, Copilot) must be generated from one source. Registry and payload can drift; the hash binds them.
- Related: P1-001, PLAYBOOK.md §2 and §4

## [ADR-002] Project dashboard is a claude.ai artifact with a db-backed request queue
- Date: 2026-12-13
- Status: accepted
- Context: The user wants one live page showing every feature, verification state, open issues and launch work, with buttons that send a task back to Claude.
- Decision: A plain artifact page (source in `dashboard/index.html`) renders an embedded status snapshot; its "Work on this" buttons write request documents to the artifact's `requests` db collection, which Claude reads with db_list at session start. Status changes are republished from the local file.
- Alternatives considered:
  - Local HTML file only — rejected: no way for a click to reach Claude.
  - Data-type dashboard driven by datasets — rejected: status is hand-curated project state, not queried data, and it needs diagrams.
- Consequences: Clicks do not wake Claude; the queue is processed when a session starts or when the user says "process the dashboard queue". The embedded snapshot must be updated on every checkpoint that changes status.
- Related: P1-001, CLAUDE.md "Dashboard"

## [ADR-003] skillbook is an internal Synopsys productivity program, not a product
- Date: 2026-12-13
- Status: accepted (user decision, this session)
- Context: BLK-001 asked whether skillbook is open source, paid, or both. The user narrowed the goal: Synopsys employees build and share skills internally so everyone can learn, reuse, raise productivity and cut token spend. Nothing is monetized.
- Decision: Scope is one firm (Synopsys), internal only. Success is measured in adoption, hours saved, reuse and tokens per task, not revenue. "Sales" and "marketing" become internal stakeholder buy-in and enablement.
- Alternatives considered:
  - Vendor-neutral commercial product — rejected by the user.
  - Generic playbook for any firm — superseded; the research stays as background.
- Consequences: Pricing, public launch, Product Hunt, npm publishing and public social posts are out of scope. Firm-specific constraints (approved AI tools, IdP, Git host, data classes, export control, customer design data) must be confirmed with Synopsys IT, security and legal before Phase 1. Supersedes the positioning parts of PLAYBOOK v0.2, not ADR-001.
- Related: BLK-001 (resolved), P1-002, docs/PLAYBOOK.md

## [ADR-004] Distribute skills through Cursor's team marketplace; keep the catalog on the company Git host
- Date: 2026-12-13
- Status: proposed — becomes accepted when the hands-on check in docs/CURSOR_FEASIBILITY.md passes
- Context: The user narrowed scope to Cursor Teams/Enterprise, where members can publish skills to a team marketplace. Cursor documents no ratings, reviews, install counts or org-wide marketplace, and member publishing has no review step.
- Decision: Cursor's team marketplace is the install path. Recommended mode A: the marketplace is an imported GitHub repo with branch protection, contributions by PR reviewed with PLAYBOOK §7a. Ratings, reviews and "check before you build" live in a catalog generated from that repo (one issue or discussion per skill), on the company Git host.
- Alternatives considered:
  - Mode B, open member publishing with after-the-fact review — faster; bad content visible until removed. User's call.
  - Company catalog as a claude.ai artifact on the user's personal account — rejected: colleagues outside the owner's claude.ai org cannot write ratings, and internal skill details would sit on a personal external account.
- Consequences: PLAYBOOK v0.6 install script, packs and hash checks are not needed for Cursor users. Only Cursor users are served. One marketplace per Cursor team; no org-level marketplace yet. The control-room artifact stays the project dashboard and holds no Synopsys skill content.
- Related: ADR-003, docs/CURSOR_FEASIBILITY.md, BLK-002

## [ADR-005] Proportional lifecycle per feature type
- Date: 2026-12-14
- Status: accepted
- Context: The user asked to follow project_execution_prompt.md and to keep building every feature one at a time. Many remaining features are documents or templates; the framework's own principles 18–19 tie verification depth to risk and forbid infrastructure added only to satisfy terminology.
- Decision: Code features (measurement tool, stop/go calculator, CI) get the full lifecycle: spec, three critique rounds, frozen contract, tests, mutation, sign-off validator, independent audit. Document/template features get a short spec, tests that assert required content, and one independent review. Change requests to signed-off code get tests-first plus one combined review and audit (as F05-CR1).
- Alternatives considered: three plan rounds for every document — rejected as manufactured review; no review for documents — rejected, they carry the safety rules.
- Consequences: Each feature's `.engineering/requirements/<ID>/` records which path it took.
- Related: docs/FEATURE_TRIAGE.md, F05-CR1
