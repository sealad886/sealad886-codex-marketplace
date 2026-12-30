---
name: design-systems
description: "Use when creating or evolving design tokens, component libraries, theming, UI documentation, or governance."
---

# Design Systems Best Practices

## When to invoke

Use when creating or evolving design tokens, component libraries, theming, UI documentation, or governance.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect current product UI, consumer frameworks, token definitions, component APIs, browser/platform targets, and accessibility acceptance. Identify installed versions, affected callers,
existing tests, and the user's requested behavior before editing.

## Workflow

1. Inventory existing components/tokens and identify required semantic states and consumer compatibility.
2. Implement the smallest coherent token/component change with documented variants, ownership, and accessible behavior.
3. Validate rendered states and consuming apps, then document version/migration impact without publishing unless authorized.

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
