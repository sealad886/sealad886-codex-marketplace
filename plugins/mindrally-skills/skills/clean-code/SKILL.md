---
name: clean-code
description: "Use when writing, reviewing, or simplifying code for readability, maintainability, and justified abstraction."
---

# Clean Code

## When to invoke

Use when writing, reviewing, or simplifying code for readability, maintainability, and justified abstraction.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect the requested behavior, existing call sites, invariants, test evidence, conventions, and change ownership. Identify installed versions, affected callers,
existing tests, and the user's requested behavior before editing.

## Workflow

1. Define the smallest coherent change and trace what callers rely on before refactoring.
2. Use intent-revealing names and direct control flow; extract shared logic only when it represents the same responsibility.
3. Compare behavior before/after and run proportionate checks while reviewing the full diff for scope and complexity.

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
