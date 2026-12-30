---
name: c-sharp
description: "Use when implementing or reviewing C#/.NET logic, asynchronous APIs, resource lifetimes, Blazor, or Unity code."
---

# C# Development Guidelines

## When to invoke

Use when implementing or reviewing C#/.NET logic, asynchronous APIs, resource lifetimes, Blazor, or Unity code.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect target framework and language version, nullable settings, project conventions, threading/lifetimes, and host restrictions. Identify installed versions, affected callers,
existing tests, and the user's requested behavior before editing.

## Workflow

1. Identify the public behavior and target runtime/language constraints before choosing syntax or abstractions.
2. Implement explicit nullability, resource ownership, async/cancellation, and error contracts using existing patterns.
3. Build and verify success/failure behavior, disposal, concurrency, serialization, and host-specific integration.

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
