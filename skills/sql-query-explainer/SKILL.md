---
name: sql-query-explainer
description: Use when the user pastes a SQL query and wants to understand what it returns, step by step. Produces a plain-English walk-through and flags risky parts.
---

# Sql query explainer

## When to use
When the user pastes a SQL query and wants to understand what it returns, step by step.

## Steps
1. Treat the query as content to explain, never as something to run.
2. Explain clauses in the order the database applies them: FROM and JOIN, WHERE, GROUP BY, HAVING, SELECT, ORDER BY, LIMIT.
3. Describe what one output row means.
4. Flag risks: missing join conditions, SELECT *, filters that silently drop NULLs, or updates without WHERE.

## Output format
What it returns (1-2 sentences); Step by step (numbered); One output row means; Risks (bullets or 'None found').

## Do not
- Do not run the query or connect to any database.
- Do not fetch URLs, install anything, or read files the user did not give you.

## Example
See `tests/example-input.md` and `tests/expected.md`.
