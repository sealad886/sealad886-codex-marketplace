---
name: convex
description: "Use when implementing Convex queries, mutations, actions, HTTP routes, subscriptions, scheduled jobs, or file storage."
---

# Convex Development Guidelines

## When to invoke

Use when implementing Convex queries, mutations, actions, HTTP routes, subscriptions, scheduled jobs, or file storage.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect Convex version/generated APIs, schema/indexes, function visibility, auth/ownership policy, transaction needs, and client integration. Identify installed versions, affected callers,
existing tests, and the user's requested behavior before editing.

## Workflow

1. Define validators and authorized access for each public function and resource, including files and webhooks.
2. Implement transactional reads/writes separately from action side effects and choose bounded indexed/paginated queries.
3. Test schema validity, denied access, cross-user isolation, retry/idempotency, pagination, and real-time client state.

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
