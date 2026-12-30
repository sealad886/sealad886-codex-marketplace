---
name: fastify-typescript
description: "Use when implementing Fastify routes, schemas, plugins/decorators, database integrations, or request tests."
---

# Fastify TypeScript Development

## When to invoke

Use when implementing Fastify routes, schemas, plugins/decorators, database integrations, or request tests.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect Fastify/Node/schema-provider versions, encapsulation tree, typed decorators, route schemas, hooks, and authorization. Identify installed versions, affected callers,
existing tests, and the user's requested behavior before editing.

## Workflow

1. Define request/response schemas and trace plugin visibility, lifecycle and authentication hooks.
2. Implement validated handlers and response serialization with explicit database/resource cleanup and safe errors.
3. Use inject and relevant live integration tests for invalid input, access, serialization, plugin readiness and shutdown.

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
