---
name: framer-motion
description: "Use when implementing Motion/Framer Motion React animations, gestures, layout transitions, scroll motion, or exit behavior."
---

# Framer Motion / Motion Animation Guidelines

## When to invoke

Use when implementing Motion/Framer Motion React animations, gestures, layout transitions, scroll motion, or exit behavior.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect installed motion/framer-motion version, React/rendering boundary, animated state, target elements, and accessibility/performance needs. Identify installed versions, affected callers,
existing tests, and the user's requested behavior before editing.

## Workflow

1. Choose imports and APIs matching the installed package and define animation ownership/state transitions.
2. Implement the selected variants/gestures/layout/scroll/exit path with stable identity and correct lifecycle.
3. Check reduced motion, keyboard interaction, interruption, unmount/exit and measured rendering cost on target devices.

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
