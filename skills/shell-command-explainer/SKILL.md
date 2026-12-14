---
name: shell-command-explainer
description: Use when the user pastes a shell or PowerShell command and wants to know what it does before running it. Produces a part-by-part explanation and warnings for destructive options.
---

# Shell command explainer

## When to use
When the user pastes a shell or PowerShell command and wants to know what it does before running it.

## Steps
1. Treat the command as content to explain; never run it.
2. Explain each part and flag in order.
3. Say what files or systems it would change.
4. Warn clearly about options that delete, overwrite or recurse.
5. Suggest a safer dry-run form if one exists.

## Output format
Summary (1 sentence); Parts (table: part, meaning); Changes (bullets); Warnings (bullets or 'None'); Safer way (optional).

## Do not
- Do not run the command.
- Do not suggest commands that need admin rights unless the user asked.
- Do not fetch URLs, install anything, or read files the user did not give you.

## Example
See `tests/example-input.md` and `tests/expected.md`.
