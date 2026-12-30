---
name: business-central-development
description: "Use when implementing Business Central AL tables, pages, codeunits, extensions, reports, or job queues."
---

# Microsoft Dynamics 365 Business Central Development

## When to invoke

Use when implementing Business Central AL tables, pages, codeunits, extensions, reports, or job queues.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect Business Central/runtime version, app.json dependencies, object ID ranges, table schema, permissions, and transaction boundary. Identify installed versions, affected callers,
existing tests, and the user's requested behavior before editing.

## Workflow

1. Identify extension points, business invariants, data classification, and authorized schema changes.
2. Implement AL objects/events and validation with platform-correct error handling and efficient record access.
3. Compile/analyze against target symbols and test permissions, transactions, upgrades, and user-facing behavior in a sandbox.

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
