---
name: flask-python
description: "Use when implementing Flask application factories, blueprints, validation, persistence, authentication, or request handling."
---

# Flask Python Development

## When to invoke

Use when implementing Flask application factories, blueprints, validation, persistence, authentication, or request handling.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect Flask/Python/extension versions, app/request context, configuration, WSGI/ASGI deployment, auth and database ownership. Identify installed versions, affected callers,
existing tests, and the user's requested behavior before editing.

## Workflow

1. Trace the route contract and app factory/configuration boundaries.
2. Implement runtime validation, explicit authentication/resource authorization and safe errors with managed client/database lifetimes.
3. Use the test client and target database checks for invalid input, sessions/CSRF, failures, context teardown and production configuration.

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
