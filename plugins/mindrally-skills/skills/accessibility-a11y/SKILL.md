---
name: accessibility-a11y
description: "Use when implementing or auditing accessible web navigation, forms, dialogs, visual content, or keyboard interactions."
---

# Accessibility (a11y) Best Practices

## When to invoke

Use when implementing or auditing accessible web navigation, forms, dialogs, visual content, or keyboard interactions.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect the UI task, conformance target, rendered DOM, focus behavior, and assistive-technology coverage. Identify installed versions, affected callers,
existing tests, and the user's requested behavior before editing.

## Workflow

1. Establish the applicable WCAG level and inspect native semantics before adding ARIA.
2. Implement accessible names, keyboard behavior, focus management, and perceivable error and status feedback.
3. Check contrast, zoom/reflow, target size, reduced motion, keyboard operation, and representative screen-reader paths.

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
