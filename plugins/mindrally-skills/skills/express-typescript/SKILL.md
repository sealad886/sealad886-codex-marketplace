---
name: express-typescript
description: "Use when implementing Express TypeScript routers, middleware, validation, authentication, or error handling."
---

# Express TypeScript Development

## When to invoke

Use when implementing Express TypeScript routers, middleware, validation, authentication, or error handling.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect Express/Node/Zod versions, route contracts, parser limits, proxy topology, auth policy, and dependency types. Identify installed versions, affected callers,
existing tests, and the user's requested behavior before editing.

## Workflow

1. Define middleware order and request/body/query/parameter plus authorization contracts.
2. Implement version-correct async handling and consume validated/transformed data before domain side effects.
3. Type-check and test malformed/oversized input, denied ownership, async failures, headers-sent behavior, and safe responses.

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
