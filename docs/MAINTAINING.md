# Maintaining skillbook (for people)

For the program lead, co-authors and the security contact. Agents follow `AGENTS.md`; this page is how people direct and check them.

## Who does what
| Role | Does | Only a person can |
|---|---|---|
| Program lead | Sets priorities, briefs agents, merges pull requests, publishes the dashboard | Answer or obtain **Confirm** items; approve outward-facing actions; change repo settings |
| Co-authors | Write and review skills; own a domain | Approve a skill against the reviewer checklist; run skills in Cursor and record the results |
| Security contact | Reviews scripts and anything flagged; owns incidents | Decide on data or secret findings (`docs/INCIDENTS.md`) |
| AI agents (Cursor and others) | Specs, code, tests, docs and seed skills, on branches, through pull requests | Nothing on this list: they propose, people decide |

## Where to look
- **What is done and what is next:** `docs/FEATURE_TRIAGE.md` (keep it current: agents are told not to pick tasks from it on their own), then the latest entries in `MEMORY.md` and `STATUS.md`.
- **What is stuck on people:** `BLOCKERS.md` and the **Confirm** items in `docs/CURSOR_QUESTIONS.md`.
- **The control room:** the dashboard page (link in `dashboard/README.md`). An agent may edit `dashboard/index.html`; the page owner republishes it.

## Brief an agent
Give one task per agent and per branch. A good brief names the feature, the files, what done looks like and what not to touch:

```
Read AGENTS.md first and follow it.
Task: <feature ID and one-line goal>, from docs/FEATURE_TRIAGE.md.
Scope: <files or folders it may change>. Do not touch: <files>.
Done means: <tests that must pass, command output to paste, docs to update>.
Open a pull request against main; do not merge it. Mark anything about Synopsys or Cursor you cannot find in the repo as **Confirm**.
```
Run agents one at a time, or give parallel agents features that touch different files. Tell an agent to push its branch and open a pull request only if you want it to; agents never merge.

## Review an agent's pull request
1. All three checks are green (`gate`, `tests (ubuntu-latest)`, `tests (windows-latest)`).
2. Read the diff, not just the summary. Look for: tests weakened or deleted; changes to `.github/`, `scripts/`, `tests/` or `tooling/` that the task did not ask for; `--no-verify`; invented facts about Synopsys or Cursor that are not marked **Confirm**.
3. For a skill, tick the reviewer checklist in the pull request template yourself, running lint from `main`.
4. Check that "verified" claims have evidence in `MEMORY.md` (a test or pasted output).
5. Merge only when you would have accepted the same change from a colleague.

## Repo settings in force
- `main` is protected, including for admins: pull request required; `gate` and both `tests` checks must pass on an up-to-date branch; no force pushes or deletion (F15).
- **Not yet on:** required code-owner review. Turn it on once co-authors replace the placeholder handle in `.github/CODEOWNERS`, so that an author is never the only possible approver.
