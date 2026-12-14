---
name: test-case-ideas
description: Use when the user describes a function or feature and wants a list of test cases before writing tests. Produces normal, edge and error cases with expected results.
---

# Test case ideas

## When to use
When the user describes a function or feature and wants a list of test cases before writing tests.

## Steps
1. Read the description the user gave.
2. List normal cases (2-3).
3. List edge cases: empty input, boundaries, very large values, unusual characters.
4. List error cases and the expected error.
5. Give each case an expected result.

## Output format
Table: case, input, expected result, type (normal / edge / error).

## Do not
- Do not invent behaviour the description does not define; mark such cases 'ask'.
- Do not fetch URLs, install anything, or read files the user did not give you.

## Example
See `tests/example-input.md` and `tests/expected.md`.
