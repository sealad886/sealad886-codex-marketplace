---
name: sql-best-practices
description: "Use when writing or reviewing SQL queries, schema constraints, indexes, transactions, pagination, or database performance."
---

# SQL correctness and query plans

## When to invoke

Use when writing or reviewing SQL queries, schema constraints, indexes, transactions, pagination, or database performance.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect database engine/version, schema and statistics, query parameters, result contract, concurrency requirements, and execution plans.
Check project instructions, local versions, existing code, and available tests.

## Workflow

1. Define required rows, null semantics, ordering, and data-integrity constraints.
2. Write dialect-correct parameterized queries and coherent transactions.
3. Compare results and plans using representative data and safe execution scope.

Read [implementation decisions](references/patterns.md) only for the relevant
API, configuration, or failure-handling detail. Consult primary documentation
for the project's installed major version before adapting an example.

## Outputs and handoff

Return behavior, paths, setup or migration, results, and gaps to the requester or lead.

## Completion evidence

Test row/null/duplicate/order cases and transactional failure; inspect representative plans and record engine-specific execution limits.
Report actual check outcomes; distinguish static review from executed behavior.

## Must not

Do not replace project conventions with arbitrary style preferences, expose
secrets, or introduce dependencies without a task need. Do not publish, deploy,
modify external resources, or run destructive commands without user authority.

---

Adapted from Mindrally/skills and modified by Andrew Cox (2026), under Apache-2.0. See [package notices](../../NOTICE.md).
