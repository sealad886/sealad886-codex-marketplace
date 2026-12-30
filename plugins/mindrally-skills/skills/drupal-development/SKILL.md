---
name: drupal-development
description: "Use when implementing Drupal modules, services, entities, routes, forms, queues, caching, or updates."
---

# Drupal Development

## When to invoke

Use when implementing Drupal modules, services, entities, routes, forms, queues, caching, or updates.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect Drupal/PHP/contrib versions, extension points, configuration/schema, access rules, cacheability and test setup. Identify installed versions, affected callers,
existing tests, and the user's requested behavior before editing.

## Workflow

1. Trace the module behavior and choose the supported entity/service/plugin/hook boundary.
2. Implement access-aware data operations, dependency injection, render/cache metadata, and validated forms/configuration.
3. Run appropriate coding/static and kernel/functional checks, including permissions, cache variation, and update behavior.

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
