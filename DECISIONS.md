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
