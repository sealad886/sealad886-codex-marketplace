---
name: css
description: "Use when implementing or debugging responsive CSS layout, cascade, themes, typography, or motion."
---

# CSS Development Guidelines

## When to invoke

Use when implementing or debugging responsive CSS layout, cascade, themes, typography, or motion.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect target browser matrix, computed styles, DOM semantics, design tokens, cascade layers, and visual/accessibility requirements. Identify installed versions, affected callers,
existing tests, and the user's requested behavior before editing.

## Workflow

1. Inspect the actual cascade and layout constraints before adding overrides.
2. Implement the selected layout/theme with intentional sizing, responsive behavior, and accessible interaction states.
3. Check browser/viewport/zoom states, overflow, focus, contrast, reduced motion, and relevant computed styles.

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
