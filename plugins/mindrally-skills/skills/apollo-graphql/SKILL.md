---
name: apollo-graphql
description: "Use when implementing Apollo Client GraphQL queries, mutations, normalized caching, pagination, or React integration."
---

# Apollo GraphQL Best Practices

## When to invoke

Use when implementing Apollo Client GraphQL queries, mutations, normalized caching, pagination, or React integration.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect Apollo Client major version, schema/generated operation types, authentication isolation, cache policies, and rendering environment. Identify installed versions, affected callers,
existing tests, and the user's requested behavior before editing.

## Workflow

1. Identify the operation and cache ownership contract, including user/session boundaries and pagination arguments.
2. Implement typed queries/mutations and version-correct hooks/links with explicit loading, error, empty, and partial-data handling.
3. Check cache updates, optimistic rollback, pagination deduplication/reset, auth changes, and server-side request isolation.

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
