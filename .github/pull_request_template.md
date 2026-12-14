## What this pull request changes
<!-- A new skill, a change to a skill, or tooling. One skill per pull request. -->

## Author checks
- [ ] `python scripts/skillbook.py lint` exits 0 (paste the summary line below)
- [ ] `python scripts/skillbook.py catalog --check` exits 0 (if not, run `python scripts/skillbook.py catalog` and commit CATALOG.md)
- [ ] The worked example passes its checks in a verified tool, and `verified_tool`, `verified_model`, `verified_date` are filled in the registry file

## Reviewer checklist (PLAYBOOK §7a): tick each item; any "no" or "unsure" blocks the merge
- [ ] I ran lint and the approved secret scanner myself, using `scripts/skillbook.py` from `origin/main` against this pull request's head, and pasted the output below
- [ ] Subject is in an open lane (Lane A; Lane B only once approved, with every technical claim traced to a public source in `references/`)
- [ ] No customer, partner, foundry or project names or codenames; no chip, node or design identifiers
- [ ] No content copied from documents the author did not write (short paraphrase plus a link only)
- [ ] Example inputs are synthetic and their source is stated
- [ ] No hostnames, paths, IPs, usernames, emails, tickets or license-server details
- [ ] No credentials, tokens or keys, even fake-looking ones
- [ ] Capability fields match the body and obey the capability rule; `allowed-tools` is read-only
- [ ] No instruction from the "instructions are code" list (install, fetch, send data out, read beyond the user's input, change settings/hooks/other skills, turn off confirmations, hide actions)
- [ ] The skill does not direct the agent to data the user's AI tool is not approved for
- [ ] Every lint FLAG is explained in a review comment or fixed
- [ ] I read every file in the skill folder, not just the diff
- [ ] A skill with `scripts/` is also approved by the security contact (CODEOWNERS)

## Lint and scanner output (pasted by the reviewer)
```
```
