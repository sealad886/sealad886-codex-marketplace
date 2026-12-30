---
name: astro
description: "Use when implementing Astro pages, islands, content collections, routing, styling, or rendering performance."
---

# Astro

## When to invoke

Use when implementing Astro pages, islands, content collections, routing, styling, or rendering performance.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect Astro version, rendering adapter/mode, page routes, content configuration, hydration needs, and existing styling. Identify installed versions, affected callers,
existing tests, and the user's requested behavior before editing.

## Workflow

1. Choose static or on-demand rendering from freshness, user data, and hosting requirements.
2. Implement pages and content loading with minimal required client hydration and version-correct collection APIs.
3. Build and check routes, dynamic path generation, assets, metadata, accessibility, and interactive island behavior.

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
