---
name: weekly-status-from-notes
description: Use when the user pastes their rough notes for the week and wants a status update for their manager or team. Produces a five-section update under 200 words.
---

# Weekly status from notes

## When to use
The user pastes rough notes about what they did, what is next and what is stuck, and asks for a weekly status, update or report.

## Steps
1. Read only the notes the user gave you.
2. Sort every item into: Done, In progress, Next week, Blocked, Needs a decision.
3. Rewrite each item as one plain sentence that starts with a verb, with any number or date from the notes kept exactly.
4. For each blocked item, say who or what it is waiting on if the notes say so.
5. Write the output in the format below, under 200 words in total.

## Output format
```
**Done**
- <item>
**In progress**
- <item>
**Next week**
- <item>
**Blocked**
- <item> (waiting on <who or what>)
**Needs a decision**
- <item>
```
Write "None" under a heading that has nothing.

## Do not
- Do not add achievements, numbers or dates that are not in the notes.
- Do not fetch URLs, install anything, or read files the user did not give you.

## Example
See `tests/example-input.md` and `tests/expected.md`.
