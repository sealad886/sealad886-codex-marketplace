---
name: django-rest-api-development
description: "Use when building Django REST Framework serializers, views, permissions, pagination, or transactional APIs."
---

# Django REST API Development

## When to invoke

Use when building Django REST Framework serializers, views, permissions, pagination, or transactional APIs.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect Django/DRF versions, API schema, authentication mode, queryset visibility, serializer writes, and database invariants. Identify installed versions, affected callers,
existing tests, and the user's requested behavior before editing.

## Workflow

1. Define HTTP/input/error contracts and caller/object/organization access rules at each endpoint.
2. Implement serializer validation, scoped querysets, explicit create/update ownership, and coherent transactions.
3. Test anonymous/wrong-owner/list/create access, invalid and partial input, concurrency, pagination, and query behavior.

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
