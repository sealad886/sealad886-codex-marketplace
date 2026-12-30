---
name: anime-js
description: "Use when building or diagnosing Anime.js timelines, SVG motion, interactive animations, or framework integration."
---

# Anime.js Animation Guidelines

## When to invoke

Use when building or diagnosing Anime.js timelines, SVG motion, interactive animations, or framework integration.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect installed Anime.js major version, animation targets, lifecycle owner, accessibility needs, and performance evidence. Identify installed versions, affected callers,
existing tests, and the user's requested behavior before editing.

## Workflow

1. Choose the installed major version API and identify the motion state and timeline ownership.
2. Implement only required animation primitives and clean up effects, listeners, and inline changes with the component lifecycle.
3. Check reduced motion, interruption/restart, unmount, SVG behavior, and performance on the target device.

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
