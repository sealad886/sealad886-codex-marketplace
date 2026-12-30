---
name: github-workflow
description: "Use when working on GitHub pull requests, review outcomes, issues, Actions, CODEOWNERS, or repository workflows."
---

# GitHub Workflow Best Practices

## When to invoke

Use when working on GitHub pull requests, review outcomes, issues, Actions, CODEOWNERS, or repository workflows.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect verified repository/remote, PR head/base revisions, policy/rulesets, review requests, checks/events, workflow permissions and user authority. Identify installed versions, affected callers,
existing tests, and the user's requested behavior before editing.

## Workflow

1. Inspect the actual task/PR state and define scoped changes with clear behavior and verification evidence.
2. Implement authorized workflow or review repairs with least-privilege triggers, trusted artifacts and revision-bound outcomes.
3. Read all actionable feedback and checks at the actual revision; verify required gates and authorized merged/published state separately.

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
