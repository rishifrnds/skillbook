---
name: decision-record-writer
description: Use when the user pastes discussion notes about a technical or process choice and wants a short decision record. Produces context, decision, alternatives and consequences.
---

# Decision record writer

## When to use
When the user pastes discussion notes about a technical or process choice and wants a short decision record.

## Steps
1. Read only the notes the user pasted.
2. Find the problem that forced a choice.
3. Find the option chosen and the options rejected, with the reason for each.
4. Write the record in the format below; mark anything not in the notes as [not stated].

## Output format
Title; Context (2-4 sentences); Decision (1-2 sentences); Alternatives considered (bullets with reasons); Consequences (bullets).

## Do not
- Do not invent reasons or options that are not in the notes.
- Do not fetch URLs, install anything, or read files the user did not give you.

## Example
See `tests/example-input.md` and `tests/expected.md`.
