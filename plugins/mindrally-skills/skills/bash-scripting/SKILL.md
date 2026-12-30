---
name: bash-scripting
description: "Use when writing or debugging Bash automation, argument parsing, pipelines, cleanup, or scheduled scripts."
---

# Bash Scripting

## When to invoke

Use when writing or debugging Bash automation, argument parsing, pipelines, cleanup, or scheduled scripts.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect target shell/version, invocation environment, arguments, path ownership, exit contracts, and permissions. Identify installed versions, affected callers,
existing tests, and the user's requested behavior before editing.

## Workflow

1. Confirm Bash versus POSIX sh requirements and inspect every command substitution, expansion, and destructive boundary.
2. Implement explicit argument validation, quoted arrays/expansions, bounded resource ownership, and deliberate error propagation.
3. Run syntax/lint and safe fixtures covering missing arguments, spaces, failures, signals, and cleanup.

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
