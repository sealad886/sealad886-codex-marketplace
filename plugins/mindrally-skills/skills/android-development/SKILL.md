---
name: android-development
description: "Use when implementing or debugging Kotlin Android UI, navigation, lifecycle, background work, or app architecture."
---

# Android Development Best Practices

## When to invoke

Use when implementing or debugging Kotlin Android UI, navigation, lifecycle, background work, or app architecture.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect Gradle/SDK/Kotlin versions, current Compose or Views stack, UI state ownership, manifest, and device requirements. Identify installed versions, affected callers,
existing tests, and the user's requested behavior before editing.

## Workflow

1. Locate the UI/data boundaries and define state, events, persistence, and lifecycle behavior for the requested feature.
2. Implement within the established Compose or Views architecture using lifecycle-aware state and cancellable work.
3. Exercise recreation, navigation, permissions, background limits, loading/error states, and relevant device UI paths.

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
