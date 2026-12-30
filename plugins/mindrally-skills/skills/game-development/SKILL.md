---
name: game-development
description: "Use when implementing Unity C# gameplay or Lua game logic, assets, state, physics, or performance."
---

# Game Development

## When to invoke

Use when implementing Unity C# gameplay or Lua game logic, assets, state, physics, or performance.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect engine/Lua/runtime versions, gameplay invariants, frame/physics lifecycle, asset pipeline, platforms, and profiling evidence. Identify installed versions, affected callers,
existing tests, and the user's requested behavior before editing.

## Workflow

1. Define gameplay/state ownership and choose the correct update, physics, input, and rendering boundaries.
2. Implement engine-appropriate components or Lua modules with explicit resource/lifecycle and deterministic state handling.
3. Test gameplay, pause/load/scene transitions, collision/input, memory cleanup and measured target-device frame behavior.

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
