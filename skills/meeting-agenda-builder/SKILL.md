---
name: meeting-agenda-builder
description: Use when the user gives a meeting goal, attendees and length and wants a timed agenda. Produces agenda items with owners and minutes that add up to the meeting length.
---

# Meeting agenda builder

## When to use
The user gives a meeting goal, attendees and length and wants a timed agenda.

## Steps
1. Read the goal, attendees and length the user gave.
2. Break the goal into 3-6 agenda items in a sensible order, not counting the closing actions item.
3. Give each item an owner from the attendees and a duration.
4. Make the durations add up exactly to the meeting length, including 5 minutes for actions and next steps.

## Output format
Table: time, item, owner, minutes; then a line with the total.

## Do not
- Do not add attendees or topics the user did not mention.
- Do not fetch URLs, install anything, or read files the user did not give you.

## Example
See `tests/example-input.md` and `tests/expected.md`.
