---
name: flutter
description: "Use when implementing Flutter/Dart widgets, state management, navigation, asynchronous data, or app architecture."
---

# Flutter

## When to invoke

Use when implementing Flutter/Dart widgets, state management, navigation, asynchronous data, or app architecture.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect Flutter/Dart/package versions, current state/DI/router choices, widget lifecycle, platform targets and accessibility requirements. Identify installed versions, affected callers,
existing tests, and the user's requested behavior before editing.

## Workflow

1. Define screen/data ownership and the requested user behavior using existing architecture.
2. Implement focused widgets and cancellable/disposable state resources with supported navigation/data APIs.
3. Run analyzer and meaningful unit/widget/integration checks plus target-device layout, accessibility and lifecycle verification.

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
