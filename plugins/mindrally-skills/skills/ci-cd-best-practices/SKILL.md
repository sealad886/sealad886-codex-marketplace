---
name: ci-cd-best-practices
description: "Use when implementing or diagnosing build/test pipelines, artifact promotion, deployment gates, or rollback procedures."
---

# CI/CD Best Practices

## When to invoke

Use when implementing or diagnosing build/test pipelines, artifact promotion, deployment gates, or rollback procedures.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect CI provider/version, triggers, tested revision, runner permissions, artifacts/cache boundaries, existing gates, and deployment authority. Identify installed versions, affected callers,
existing tests, and the user's requested behavior before editing.

## Workflow

1. Map triggers and revision identity to build, verification, artifact promotion, and required approvals.
2. Implement deterministic installs and isolated jobs with minimal permissions, trustworthy artifacts, bounded execution, and explicit dependencies.
3. Validate provider syntax and actual runs; diagnose first meaningful failures and verify authorized rollout/recovery behavior.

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
