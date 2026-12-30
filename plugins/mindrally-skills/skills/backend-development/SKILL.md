---
name: backend-development
description: "Use when implementing backend logic in C++ or Elixir/Phoenix."
---

# Backend Development

## When to invoke

Use when implementing backend logic in C++ or Elixir/Phoenix.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect language/toolchain, resource ownership, service/contexts, concurrency boundaries, error contracts, and persistence. Identify installed versions, affected callers,
existing tests, and the user's requested behavior before editing.

## Workflow

1. Locate domain and I/O boundaries and preserve the project error and ownership model.
2. Implement the selected C++ resource-safe or Elixir context/supervision path with explicit expected failures.
3. Verify domain behavior, lifetime/concurrency failures, cancellation, and transport/database boundaries.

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
