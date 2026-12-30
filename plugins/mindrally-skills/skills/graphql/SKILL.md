---
name: graphql
description: "Use when designing GraphQL schemas, resolvers, mutations, generated clients, pagination, or query limits."
---

# GraphQL

## When to invoke

Use when designing GraphQL schemas, resolvers, mutations, generated clients, pagination, or query limits.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect schema/server/client versions, resolver/data ownership, nullability/error contract, auth rules, loader scope, and query workload. Identify installed versions, affected callers,
existing tests, and the user's requested behavior before editing.

## Workflow

1. Define domain fields, input constraints, nullability and caller/resource authorization before resolver changes.
2. Implement bounded typed operations and request-scoped loading/caching with explicit mutation transaction semantics.
3. Validate schema/operations and test access, null/error propagation, pagination, N+1 behavior and query-cost limits.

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
