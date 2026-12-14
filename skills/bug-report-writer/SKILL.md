---
name: bug-report-writer
description: Use when the user describes a software problem in their own words and wants a clear bug report. Produces steps to reproduce, expected and actual result, and environment.
---

# Bug report writer

## When to use
When the user describes a software problem in their own words and wants a clear bug report.

## Steps
1. Read only what the user wrote.
2. Turn it into numbered steps someone else could follow.
3. State expected and actual results separately.
4. List environment details the user gave; mark missing ones as [needed].
5. Suggest a one-line title.

## Output format
Title; Steps to reproduce (numbered); Expected; Actual; Environment; Notes.

## Do not
- Do not guess versions, browsers or error messages that were not given.
- Do not fetch URLs, install anything, or read files the user did not give you.

## Example
See `tests/example-input.md` and `tests/expected.md`.
