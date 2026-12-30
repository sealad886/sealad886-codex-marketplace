---
name: gitflow
description: "Use when working in a repository that explicitly uses Gitflow feature, develop, release, or hotfix branches."
---

# Gitflow

## When to invoke

Use when working in a repository that explicitly uses Gitflow feature, develop, release, or hotfix branches.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect documented branching model, main/develop identities, status/worktrees, release base, version sources and mutation authority. Identify installed versions, affected callers,
existing tests, and the user's requested behavior before editing.

## Workflow

1. Confirm Gitflow is actually the repository policy and inspect pending/shared work before switching branches.
2. Plan or implement the authorized feature/release/hotfix path with verified source/destination refs and focused changes.
3. Verify review/CI/integration and required back-merges; tag/publish/delete only under the corresponding authority.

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
