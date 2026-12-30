---
name: styled-components-best-practices
description: "Use when implementing styled-components themes, dynamic styles, transient props, SSR, or React styling performance."
---

# Styled-components runtime and styling

## When to invoke

Use when implementing styled-components themes, dynamic styles, transient props, SSR, or React styling performance.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect styled-components/React/framework versions, theme typing, forwarded props, SSR pipeline, and style output.
Check project instructions, local versions, existing code, and available tests.

## Workflow

1. Extend the existing token/theme and component boundary.
2. Implement valid CSS and deliberate prop forwarding without recreating component types during render.
3. Verify accessibility, hydration, responsive states, and measured style/render costs.

Read [implementation decisions](references/patterns.md) only for the relevant
API, configuration, or failure-handling detail. Consult primary documentation
for the project's installed major version before adapting an example.

## Outputs and handoff

Return behavior, paths, setup or migration, results, and gaps to the requester or lead.

## Completion evidence

Run type/build checks plus styled UI/hydration checks, confirming styling props are absent from unintended DOM output.
Report actual check outcomes; distinguish static review from executed behavior.

## Must not

Do not replace project conventions with arbitrary style preferences, expose
secrets, or introduce dependencies without a task need. Do not publish, deploy,
modify external resources, or run destructive commands without user authority.

---

Adapted from Mindrally/skills and modified by Andrew Cox (2026), under Apache-2.0. See [package notices](../../NOTICE.md).
