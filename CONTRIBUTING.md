# Contributing a skill

A skill is a folder with a `SKILL.md` that teaches an AI coding tool one job the way your best colleague does it. One skill per pull request. You need Python 3 and a branch or fork of this repo.

**Start:** copy `templates/skill/` to `skills/<name>/` and `templates/registry.yaml` to `registry/<name>.yaml`. `<name>` is lowercase letters, digits and hyphens, and must match the folder name and the `name:` line in `SKILL.md`.

## What you may write about
- **Lane A (open now):** general work practice — writing, email, meetings, generic code review, general scripting, data handling with public tools, IT and admin how-tos.
- **Lane B (only once approved in writing; not open yet, the control room shows when it opens):** public-standards engineering — SystemVerilog/UVM practice, Tcl, Python, Make, Git — built only from public standards and open-source docs, with every technical claim traced to a public source in `references/`. Lane B skills use `domain: public-engineering`.
- **Closed:** anything specific to an EDA product flow, product source or internal documentation, process/PDK/foundry data, IP design detail, customer projects, or third-party licensed documentation.
- **Export control:** if a skill might need a site or nationality restriction, do not commit it anywhere; ask trade compliance first.

## Never include
- Customer, partner, foundry or project names and codenames; chip, node or design identifiers.
- Real logs, netlists, tickets, transcripts, design files or anything copied from documents you did not write (a short paraphrase plus a link is fine).
- Hostnames, internal URLs, paths, IP addresses, usernames, emails, license-server details.
- Credentials, tokens or keys — even fake-looking ones.
- Real colleagues' names in examples: example inputs are synthetic, labelled "Source: synthetic", and invented end to end.

## Write it
1. **One job per skill.** If describing it needs "and", make two skills.
2. **The description says when to use it**, in at most 2 sentences and under 300 characters, starting "Use when …" and naming a specific situation. Lint refuses "any task", "all tasks", "every task", "anything", "everything" and "always use", and flags a bare "always" or "every": a broad description loads in unrelated sessions and costs tokens everywhere. No URLs, `www.`, `@` or `#<number>` (the Git host turns them into links; lint refuses them).
3. **Body:** numbered steps the agent follows. Put long material in `references/`, in your own words.
4. **Scripts** only if they meet the PLAYBOOK §4 conditions: standard library, or dependencies pinned with hashes and SCA-checked; no network; no install at runtime; writes only to a stated output folder; no obfuscation; under 300 lines. The security contact and a co-author must both approve.
5. **One worked example:** `tests/example-input.md` (synthetic) and `tests/expected.md` written as checks you can see are present or absent, before you run anything.
6. **Capability fields** in your registry file, honestly; `allowed-tools` may list only Read, Grep, Glob, LS.
7. **Stay in an open lane** (above).
8. **Owner and backup owner** in the registry file: names or roles, no `@`, no email. Pick `domain` from the list in the template.

Habits that make skills good (adapted from earlier skill work):
- **Verb honesty:** the agent can only use the tools it has. If a step needs a program the agent cannot run, write it as a handoff ("ask the user to run X and paste the result"), never as something the agent does.
- **State coverage:** if the procedure may stop early or skip input, the output must say what it covered.
- **Say what a wrong answer looks like**, so a reader can catch a bad result.

## Instructions are code
The agent does what the skill says. A skill (body, references, examples, and the frontmatter — the `---` header at the top of `SKILL.md`) must not tell the agent to install software, fetch URLs, send data anywhere, read files beyond what the user gives it, change permissions, settings, hooks or other skills, turn off confirmations, or hide anything from the user.

**Capability rule:** if `reads_untrusted_input: yes` (logs, PR text, third-party code, web pages), then `outbound: none` and `executes: no`. `touches_private_data: customer` is never allowed.

## Check it
```
python scripts/skillbook.py lint --skill skills/<name>     # while writing
python scripts/skillbook.py lint                           # whole repo: must exit 0
python scripts/skillbook.py catalog                        # regenerate CATALOG.md and commit it
python scripts/skillbook.py catalog --check                # must exit 0
```
ERROR lines block the merge. FLAG lines are for the reviewer: fix them or explain them in the pull request. Then run your worked example in your AI tool and fill `verified_tool`, `verified_model`, `verified_date` (YYYY-MM-DD).

## Open a pull request
Fill the author checks in the pull request template. A co-author reviews it with the checklist in the template and runs the checks themselves. Any "no" or "unsure" blocks the merge. Skills with `scripts/` also need the security contact. Do not publish a skill directly from Cursor's UI: only merged skills are shared.

## After it is merged
- Colleagues find it in `CATALOG.md` and install it as described in `INSTALL.md`.
- Feedback arrives as issues titled `skill: <name>`; you own replying and improving.
- Every change is a new pull request through the same checks.
- **Found a problem in any skill?** Open an issue labelled `incident`, titled without the sensitive detail, and tell the security contact the same day if it involves data or secrets. Never paste the sensitive content into the issue. Findings are counted, never penalised.
