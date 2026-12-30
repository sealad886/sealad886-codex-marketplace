---
name: drizzle-orm
description: "Use when implementing Drizzle schema, typed queries, relations, transactions, drivers, or migrations."
---

# Drizzle ORM Development Guidelines

## When to invoke

Use when implementing Drizzle schema, typed queries, relations, transactions, drivers, or migrations.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect installed Drizzle ORM/Kit versions, dialect/driver, live schema/migrations, query contract, transaction and ownership rules. Identify installed versions, affected callers,
existing tests, and the user's requested behavior before editing.

## Workflow

1. Inspect dialect/driver capabilities and define database constraints plus query/result semantics.
2. Implement parameterized queries, explicit relations/keys, bounded stable pagination, and required transactions.
3. Type-check and test against the intended database/driver; review generated SQL and authorized migration plans.

Load [implementation guidance](references/implementation.md) only for the selected
feature, API, or verification concern; follow its primary links for version details.

## Outputs and handoff

Return behavior, paths, setup or migration, results, and gaps to the requester or lead.

## Completion evidence

Check the public boundary and a failure case. Distinguish review, tests, and runtime acceptance.

## Must not

Preserve the stack, dependencies, and architecture unless required. Protect secrets and private data. Require user authority
for external writes, deployments, costs, or destructive changes.

---

Adapted from Mindrally/skills and modified by Andrew Cox (2026), under Apache-2.0. See [package notices](../../NOTICE.md).
