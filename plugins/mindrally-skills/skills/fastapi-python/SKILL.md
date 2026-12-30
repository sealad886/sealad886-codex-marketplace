---
name: fastapi-python
description: "Use when implementing FastAPI endpoints, dependencies, Pydantic models, lifespan, or async data access."
---

# FastAPI Python

## When to invoke

Use when implementing FastAPI endpoints, dependencies, Pydantic models, lifespan, or async data access.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect FastAPI/Pydantic version, API schema, dependency lifetimes, auth policy, database clients, and request limits. Identify installed versions, affected callers,
existing tests, and the user's requested behavior before editing.

## Workflow

1. Define route input/output/error and resource authorization contracts.
2. Implement validated models and dependencies with correct sync/async resource lifecycle and safe serialization.
3. Test validation, response shape, denied access, cancellation/errors, lifespan cleanup, and actual client/database behavior.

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
