---
name: deno-typescript
description: "Use when implementing Deno TypeScript services, permissions, module resolution, KV, or native tooling."
---

# Deno TypeScript Development

## When to invoke

Use when implementing Deno TypeScript services, permissions, module resolution, KV, or native tooling.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect installed Deno version, deno.json/lockfile, imports, npm/JSR dependencies, runtime permissions, and target host. Identify installed versions, affected callers,
existing tests, and the user's requested behavior before editing.

## Workflow

1. Inspect runtime and module/version constraints and define the minimum I/O permissions for the task.
2. Implement web-standard handlers and runtime validation using the current dependency/configuration workflow.
3. Run format/lint/type checks and behavior tests, then verify denied permissions, resource cleanup, and packaged behavior.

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
