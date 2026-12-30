---
name: clean-architecture
description: "Use when designing or refactoring dependency boundaries in Flutter or Go applications."
---

# Clean Architecture

## When to invoke

Use when designing or refactoring dependency boundaries in Flutter or Go applications.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect requested behavior, module imports, domain rules, I/O adapters, tests, and existing architectural decisions. Identify installed versions, affected callers,
existing tests, and the user's requested behavior before editing.

## Workflow

1. Trace dependencies and identify the concrete coupling or testing problem the change must solve.
2. Define the smallest boundary that keeps domain policy independent from transport/storage details.
3. Implement wiring in the composition root and verify domain behavior plus real adapter contracts.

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
