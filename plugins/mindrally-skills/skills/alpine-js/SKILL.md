---
name: alpine-js
description: "Use when building or repairing lightweight Alpine.js reactive components and backend-rendered interactions."
---

# Alpine.js Development

## When to invoke

Use when building or repairing lightweight Alpine.js reactive components and backend-rendered interactions.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect Alpine version and startup, rendered markup, component state, and any Livewire integration. Identify installed versions, affected callers,
existing tests, and the user's requested behavior before editing.

## Workflow

1. Map each interaction to local x-data state, bindings, and events.
2. Implement state changes with native accessible controls and select x-show or x-if based on lifecycle needs.
3. Check initialization, focus, repeated rendering, outside clicks, and form failures.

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
