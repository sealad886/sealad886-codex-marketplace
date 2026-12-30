---
name: angular-development
description: "Use when implementing or debugging Angular components, templates, signals, dependency injection, forms, or routing."
---

# Angular Development

## When to invoke

Use when implementing or debugging Angular components, templates, signals, dependency injection, forms, or routing.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect Angular/TypeScript versions, standalone or NgModule structure, templates, routing, state, and test tooling. Identify installed versions, affected callers,
existing tests, and the user's requested behavior before editing.

## Workflow

1. Identify the component/state boundary and choose APIs supported by the installed Angular version.
2. Implement typed inputs, outputs, services, forms, and templates with explicit ownership and accessible semantics.
3. Verify rendered behavior, asynchronous updates, error handling, route loading, and relevant performance measurements.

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
