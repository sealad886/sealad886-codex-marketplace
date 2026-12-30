---
name: figma-integration
description: "Use when implementing a Figma design, mapping design tokens/components, exporting assets, or comparing design and rendered UI."
---

# Figma Integration Guidelines

## When to invoke

Use when implementing a Figma design, mapping design tokens/components, exporting assets, or comparing design and rendered UI.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect authorized file/node identifiers and version, actual Figma/MCP/REST tool schemas, existing components/tokens, and responsive/interaction requirements. Identify installed versions, affected callers,
existing tests, and the user's requested behavior before editing.

## Workflow

1. Read the selected design nodes and identify layout, variants, assets, token references, and ambiguous behavior.
2. Map intent onto existing implementation components and export only required authorized assets.
3. Compare rendered states/viewports and accessibility against the design; report concrete deviations and unresolved interaction requirements.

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
