---
name: spreadsheet-formula-helper
description: Use when the user describes a calculation they want in a spreadsheet and needs the formula and an explanation. Produces a formula for Excel or Google Sheets with a worked example.
---

# Spreadsheet formula helper

## When to use
When the user describes a calculation they want in a spreadsheet and needs the formula and an explanation.

## Steps
1. Ask yourself which cells hold the inputs; if the user did not say, assume and state the cell references.
2. Write the formula.
3. Explain each function in it in plain words.
4. Show a small worked example with numbers.
5. Mention one common mistake to avoid.

## Output format
Formula (code block); How it works (bullets); Example (small table); Watch out (1 bullet).

## Do not
- Do not use add-ons or scripts; use built-in functions only.
- Do not fetch URLs, install anything, or read files the user did not give you.

## Example
See `tests/example-input.md` and `tests/expected.md`.
