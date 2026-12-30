---
name: fortran
description: "Use when implementing or reviewing modern Fortran modules, numerical procedures, kinds, arrays, C interfaces, or builds."
---

# Modern Fortran Development

## When to invoke

Use when implementing or reviewing modern Fortran modules, numerical procedures, kinds, arrays, C interfaces, or builds.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect compiler/standard/flags, numeric accuracy/units, array shape/lifetime, interoperability ABI, and existing build/tests. Identify installed versions, affected callers,
existing tests, and the user's requested behavior before editing.

## Workflow

1. Define numerical preconditions, kinds, units, shape contracts and supported compiler standards.
2. Implement module procedures with explicit interfaces, allocation/intent/error semantics, and stable numerical algorithms.
3. Compile with relevant warnings/runtime checks and compare numerical/boundary results using justified absolute/relative tolerances.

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
