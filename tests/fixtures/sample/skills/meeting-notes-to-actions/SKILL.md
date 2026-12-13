---
name: meeting-notes-to-actions
description: Use when the user pastes raw meeting notes and wants a list of decisions and action items with owners and due dates. Produces a short summary ready to send to attendees.
---

# Meeting notes to actions

## When to use
The user pastes notes from a meeting (bullets, chat log or transcript) and asks for actions, a recap or follow-ups.

## Steps
1. Read only the notes the user gave you.
2. Pull out every decision: something the group agreed, chose or rejected.
3. Pull out every action item: a task someone will do. For each, find the owner and due date if the notes say them. If not, write "owner?" or "date?" rather than guessing.
4. Pull out open questions that nobody answered.
5. Write the output in the format below. Keep each line under 20 words.

## Output format
```
**Decisions**
- <decision>

**Actions**
| # | Action | Owner | Due |
|---|---|---|---|
| 1 | <action> | <owner or "owner?"> | <date or "date?"> |

**Open questions**
- <question>
```
Leave a section out only if it would be empty, and say "None" instead.

## Do not
- Do not invent owners, dates or decisions that are not in the notes.
- Do not fetch URLs, install anything, or read files the user did not give you.
- Do not include side comments or small talk from the notes.

## Example
See `tests/example-input.md` and `tests/expected.md`.
