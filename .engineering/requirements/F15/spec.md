# REQ-F15 — Branch protection on main (GitHub, pilot repo)

Revision 1 (2026-12-14). Approved by the user in chat ("Yes, protect main"). Source: PLAYBOOK §7a.5, F14 known limit 2, F22 review finding 2.

## Settings applied (GitHub API, branches/main/protection)
- Pull request required for every change; approvals required: 0.
- Required status checks, strict (branch up to date): `gate`, `tests (ubuntu-latest)`, `tests (windows-latest)`.
- enforce_admins: true (the owner and any agent using the owner's token are bound too).
- Force pushes and branch deletion blocked.

## Deliberately not set (yet)
- require_code_owner_reviews / approvals >= 1: CODEOWNERS has one handle (the repo owner); GitHub does not let an author approve their own PR, so this would block every merge or force an admin bypass that also skips checks. Turn on when co-author handles replace the placeholder (Confirm).
- Company Git host protection: same settings to be applied there (Confirm H1).

## Evidence
See MEMORY.md F15-001: API readback and a refused direct push to main.
