---
name: gitlab-workflow
description: "Use when working on GitLab merge requests, pipelines, environments, security jobs, issues, or repository gates."
---

# GitLab Workflow Best Practices

## When to invoke

Use when working on GitLab merge requests, pipelines, environments, security jobs, issues, or repository gates.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect GitLab offering/version/tier, MR head/base, CI includes/expanded jobs, runner scopes, variables, protected environments and task authority. Identify installed versions, affected callers,
existing tests, and the user's requested behavior before editing.

## Workflow

1. Inspect MR policy and pipeline sources/revisions before changing jobs or review state.
2. Implement focused provider-correct CI/rules/artifacts with isolated dependencies, least privilege and protected deployments.
3. Validate expanded configuration and actual pipelines/reviews, then verify authorized integration and cleanup from readback.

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
