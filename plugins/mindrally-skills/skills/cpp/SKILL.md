---
name: cpp
description: "Use when implementing or reviewing C++ ownership, concurrency, language features, error handling, or performance."
---

# C++ Development Guidelines

## When to invoke

Use when implementing or reviewing C++ ownership, concurrency, language features, error handling, or performance.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect compiler/standard/library versions, build targets, ownership/lifetime contracts, exception policy, and threading model. Identify installed versions, affected callers,
existing tests, and the user's requested behavior before editing.

## Workflow

1. Trace value/resource lifetimes and public invariants before choosing types or concurrency primitives.
2. Implement the simplest supported value/RAII design with explicit non-owning views, synchronization, and failure contracts.
3. Build with target compilers and run focused behavior tests, relevant sanitizers, and measured performance checks.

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
