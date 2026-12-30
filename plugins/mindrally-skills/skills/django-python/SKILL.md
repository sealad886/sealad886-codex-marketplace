---
name: django-python
description: "Use when implementing Django models, forms, views, authentication, migrations, or query performance."
---

# Django Python

## When to invoke

Use when implementing Django models, forms, views, authentication, migrations, or query performance.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect Django/Python version, URL/view/model/form boundaries, database constraints, auth policy, and deployment settings. Identify installed versions, affected callers,
existing tests, and the user's requested behavior before editing.

## Workflow

1. Trace the requested view/domain behavior and define input, permission, and transaction contracts.
2. Implement forms/model/query behavior using existing Django features and explicit side-effect ownership.
3. Check invalid input, access/CSRF, database constraints, query counts, migration behavior, and deployment-specific settings.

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
