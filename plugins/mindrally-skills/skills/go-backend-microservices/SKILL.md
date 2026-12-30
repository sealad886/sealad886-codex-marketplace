---
name: go-backend-microservices
description: "Use when implementing Go service boundaries, request cancellation, distributed calls, telemetry or graceful shutdown."
---

# Go Backend Development for Microservices

## When to invoke

Use when implementing Go service boundaries, request cancellation, distributed calls, telemetry or graceful shutdown.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect go.mod/toolchain, public handler/service contracts, callers, shared state, downstream resources, auth and deployment constraints. Identify installed versions, affected callers,
existing tests, and the user's requested behavior before editing.

## Workflow

1. Trace the request/domain/resource path and define errors, ownership, cancellation and authorization invariants.
2. Implement supported routing/data APIs with bounded parsing, contextual I/O, explicit synchronization and coherent side effects.
3. Run focused tests and appropriate race/integration checks; verify timeout, shutdown, invalid input and denied-resource behavior.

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
