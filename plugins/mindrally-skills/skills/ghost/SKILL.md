---
name: ghost
description: "Use when implementing Ghost CMS Handlebars themes, assets, membership UI, metadata, or performance."
---

# Ghost CMS Theme Development

## When to invoke

Use when implementing Ghost CMS Handlebars themes, assets, membership UI, metadata, or performance.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect Ghost/theme version, templates/helpers, package config/image sizes, memberships/tier access, assets and rendered content states. Identify installed versions, affected callers,
existing tests, and the user's requested behavior before editing.

## Workflow

1. Inspect theme routes, helper contexts, content types, design tokens and membership access requirements.
2. Implement supported Handlebars/helper composition with accessible responsive assets and explicit member/guest behavior.
3. Run the supported theme validator and check rendered posts/pages, paid/free/guest states, pagination, metadata and assets.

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
