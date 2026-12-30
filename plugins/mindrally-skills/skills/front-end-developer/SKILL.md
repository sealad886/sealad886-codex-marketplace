---
name: front-end-developer
description: "Use when implementing or reviewing web UI in React, Next.js, JavaScript, TypeScript, HTML, or CSS."
---

# Front-End Developer

## When to invoke

Use when implementing or reviewing web UI in React, Next.js, JavaScript, TypeScript, HTML, or CSS.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect user flow and design, current framework/render boundary, component/state/data contracts, styling system, and browser/accessibility targets. Identify installed versions, affected callers,
existing tests, and the user's requested behavior before editing.

## Workflow

1. Trace user interaction and data flow, reuse existing components and resolve essential behavior/design ambiguity.
2. Implement complete loading/empty/error/success states with semantic controls and correct framework syntax.
3. Build/type-check and exercise the critical interaction, responsive states, keyboard access and relevant rendering/performance evidence.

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
