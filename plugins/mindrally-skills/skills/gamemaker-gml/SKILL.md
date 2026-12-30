---
name: gamemaker-gml
description: "Use when implementing GML scripts, object events, gameplay state machines, collision, save data, or performance."
---

# GameMaker Language (GML) Development

## When to invoke

Use when implementing GML scripts, object events, gameplay state machines, collision, save data, or performance.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect GameMaker/runtime version, room/object/event order, movement model, resource ownership, input and save contracts. Identify installed versions, affected callers,
existing tests, and the user's requested behavior before editing.

## Workflow

1. Define initialization, simulation, drawing and cleanup responsibilities with explicit state/instance ownership.
2. Implement the feature with a single movement/collision authority, valid instance references, and owned dynamic resources.
3. Test gameplay, falling/landing, pause, room transitions, destruction/removal, save migration, and target-runner behavior.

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
