---
name: bitbucket-workflow
description: "Use when working on Bitbucket pull requests, Pipelines, merge checks, or Jira-linked development."
---

# Bitbucket Workflow Best Practices

## When to invoke

Use when working on Bitbucket pull requests, Pipelines, merge checks, or Jira-linked development.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect Bitbucket Cloud versus Data Center, plan/features, branch policy, pipeline YAML, PR revision, and integration permissions. Identify installed versions, affected callers,
existing tests, and the user's requested behavior before editing.

## Workflow

1. Inspect established branch/review rules and keep the PR focused with reproducible verification evidence.
2. Implement and validate version-correct pipeline steps, artifacts, services, caches, and protected deployment boundaries.
3. Read back actual builds/reviews/merge conditions and distinguish pending checks from completed outcomes.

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
