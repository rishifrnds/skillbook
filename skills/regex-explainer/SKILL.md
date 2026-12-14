---
name: regex-explainer
description: Use when the user pastes a regular expression and wants it explained in plain English with examples that match and do not match. Produces a piece-by-piece explanation and a small test table.
---

# Regex explainer

## When to use
The user pastes a regular expression and wants it explained in plain English with examples that match and do not match.

## Steps
1. State which regex flavour you assume (for example Python or JavaScript) if the user did not say.
2. Split the pattern into its parts.
3. Explain each part in plain English, in order.
4. Give three strings that match and three that do not, and say why.
5. Point out surprising behaviour, such as greedy matching or missing anchors.

## Output format
Pattern parts (table: part, meaning); Matches (3); Does not match (3); Watch out (bullets).

## Do not
- Do not claim a string matches without checking it against each part.
- Do not fetch URLs, install anything, or read files the user did not give you.

## Example
See `tests/example-input.md` and `tests/expected.md`.
