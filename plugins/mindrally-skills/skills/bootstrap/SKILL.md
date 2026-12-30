---
name: bootstrap
description: "Use when implementing Bootstrap responsive layouts, interactive components, forms, or themes."
---

# Bootstrap Development

## When to invoke

Use when implementing Bootstrap responsive layouts, interactive components, forms, or themes.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect Bootstrap major version, CSS/JS imports, existing tokens, component markup, and accessibility requirements. Identify installed versions, affected callers,
existing tests, and the user's requested behavior before editing.

## Workflow

1. Choose grid/utilities/components supported by the installed version and preserve semantic markup.
2. Implement responsive states and required JavaScript behavior with accessible labels and focus handling.
3. Test viewport changes, keyboard interaction, validation feedback, contrast, and component lifecycle.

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
