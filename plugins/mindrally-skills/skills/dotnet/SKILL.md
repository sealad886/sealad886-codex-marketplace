---
name: dotnet
description: "Use when implementing .NET backend APIs, EF Core data access, DI, async operations, validation, or integration tests."
---

# .NET Development Guidelines

## When to invoke

Use when implementing .NET backend APIs, EF Core data access, DI, async operations, validation, or integration tests.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect target framework, ASP.NET/EF/provider versions, endpoint contracts, DI lifetimes, database schema, and auth/transaction boundaries. Identify installed versions, affected callers,
existing tests, and the user's requested behavior before editing.

## Workflow

1. Define requested API/domain behavior and inspect the existing architecture and persistence path.
2. Implement typed validation, asynchronous/cancellable work, scoped EF operations, and explicit authorization/error handling.
3. Build and test API plus database contracts using the target provider where semantics matter.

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
