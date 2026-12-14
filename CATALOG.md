# Skill catalog

Skills shared by colleagues for AI coding tools. Each one is reviewed before it is listed here. Find one that fits before writing your own, and rate the ones you use.

## Before you build a new skill

- Search this page (Ctrl+F) for the task you have in mind.
- Run `python scripts/skillbook.py lint`: it flags skills whose descriptions nearly duplicate yours.
- Improve an existing skill by pull request instead of copying it.

This page lists skills in this repo. Skills published straight from Cursor's UI are not listed here; to list one, open a pull request adding it under `skills/`. If a skill folder is missing here, the page is stale: run `python scripts/skillbook.py catalog`.

AI agents: read the `description:` line of `skills/*/SKILL.md` rather than this page.

Domains: [code-review](#code-review), [data-analysis](#data-analysis), [it-and-admin](#it-and-admin), [scripting](#scripting), [writing](#writing)

## code-review

| Skill | What it is for | Owner | Verified | Capabilities | Feedback |
|---|---|---|---|---|---|
| [commit-message-writer](skills/commit-message-writer/SKILL.md) | Use when the user pastes a small diff and wants a commit message in a conventional-commit format. Produces a type-prefixed subject line and a short body. | program-lead | not yet | reads untrusted input | open an issue titled "skill: commit-message-writer" |
| [pr-description-from-diff](skills/pr-description-from-diff/SKILL.md) | Use when the user pastes a code diff and asks for a pull request title and description. Produces a title, a summary, a change list and a testing section. | program-lead | not yet | reads untrusted input | open an issue titled "skill: pr-description-from-diff" |
| [python-review-checklist](skills/python-review-checklist/SKILL.md) | Use when the user pastes a Python function or diff and wants a quick review for readability, error handling and test gaps. Produces a short list of findings with suggested fixes. | program-lead | not yet | reads untrusted input | open an issue titled "skill: python-review-checklist" |
| [test-case-ideas](skills/test-case-ideas/SKILL.md) | Use when the user describes a function or feature and wants a list of test cases before writing tests. Produces normal, edge and error cases with expected results. | program-lead | not yet | none | open an issue titled "skill: test-case-ideas" |

## data-analysis

| Skill | What it is for | Owner | Verified | Capabilities | Feedback |
|---|---|---|---|---|---|
| [spreadsheet-formula-helper](skills/spreadsheet-formula-helper/SKILL.md) | Use when the user describes a calculation they want in a spreadsheet and needs the formula and an explanation. Produces a formula for Excel or Google Sheets with a worked example. | program-lead | not yet | none | open an issue titled "skill: spreadsheet-formula-helper" |
| [sql-query-explainer](skills/sql-query-explainer/SKILL.md) | Use when the user pastes a SQL query and wants to understand what it returns, step by step. Produces a plain-English walk-through and flags risky parts. | program-lead | not yet | reads untrusted input | open an issue titled "skill: sql-query-explainer" |

## it-and-admin

| Skill | What it is for | Owner | Verified | Capabilities | Feedback |
|---|---|---|---|---|---|
| [shell-command-explainer](skills/shell-command-explainer/SKILL.md) | Use when the user pastes a shell or PowerShell command and wants to know what it does before running it. Produces a part-by-part explanation and warnings for destructive options. | program-lead | not yet | reads untrusted input | open an issue titled "skill: shell-command-explainer" |

## scripting

| Skill | What it is for | Owner | Verified | Capabilities | Feedback |
|---|---|---|---|---|---|
| [regex-explainer](skills/regex-explainer/SKILL.md) | Use when the user pastes a regular expression and wants it explained in plain English with examples that match and do not match. Produces a piece-by-piece explanation and a small test table. | program-lead | not yet | reads untrusted input | open an issue titled "skill: regex-explainer" |

## writing

| Skill | What it is for | Owner | Verified | Capabilities | Feedback |
|---|---|---|---|---|---|
| [bug-report-writer](skills/bug-report-writer/SKILL.md) | Use when the user describes a software problem in their own words and wants a clear bug report. Produces steps to reproduce, expected and actual result, and environment. | program-lead | not yet | none | open an issue titled "skill: bug-report-writer" |
| [decision-record-writer](skills/decision-record-writer/SKILL.md) | Use when the user pastes discussion notes about a technical or process choice and wants a short decision record. Produces context, decision, alternatives and consequences. | program-lead | not yet | none | open an issue titled "skill: decision-record-writer" |
| [document-tldr](skills/document-tldr/SKILL.md) | Use when the user pastes a long document or email thread (not meeting notes) and wants a short summary for busy readers. Produces a TL;DR, key decisions, open risks and asks. | program-lead | not yet | reads untrusted input | open an issue titled "skill: document-tldr" |
| [email-reply-drafter](skills/email-reply-drafter/SKILL.md) | Use when the user pastes an email they received and wants a short, polite reply that answers each question in it. Produces a reply under 150 words. | program-lead | not yet | reads untrusted input | open an issue titled "skill: email-reply-drafter" |
| [meeting-agenda-builder](skills/meeting-agenda-builder/SKILL.md) | Use when the user gives a meeting goal, attendees and length and wants a timed agenda. Produces agenda items with owners and minutes that add up to the meeting length. | program-lead | not yet | none | open an issue titled "skill: meeting-agenda-builder" |
| [meeting-notes-to-actions](skills/meeting-notes-to-actions/SKILL.md) | Use when the user pastes raw meeting notes and wants a list of decisions and action items with owners and due dates. Produces a short summary ready to send to attendees. | program-lead | not yet | none | open an issue titled "skill: meeting-notes-to-actions" |
| [weekly-status-from-notes](skills/weekly-status-from-notes/SKILL.md) | Use when the user pastes their rough notes for the week and wants a status update for their manager or team. Produces a five-section update under 200 words. | program-lead | not yet | none | open an issue titled "skill: weekly-status-from-notes" |

Generated by skillbook.py catalog (lint 1.0, rules 2). Do not edit by hand; run `python scripts/skillbook.py catalog`.
