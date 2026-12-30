---
name: blender-python-addon
description: "Use when building Blender bpy operators, panels, properties, registration, or extension packages."
---

# Blender Python Add-on Development

## When to invoke

Use when building Blender bpy operators, panels, properties, registration, or extension packages.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect Blender version, extension/add-on format, scene/context/mode, data ownership, and operator side effects. Identify installed versions, affected callers,
existing tests, and the user's requested behavior before editing.

## Workflow

1. Choose the target extension format and define context requirements and owned registrations.
2. Implement data/operator/UI boundaries with reversible registration and context-safe mesh/data changes.
3. Test clean-profile install, enable, operators, undo, disable, re-enable, and representative scene behavior.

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
