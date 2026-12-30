---
name: autogen-development
description: "Use when building AutoGen AgentChat agents, tools, teams, state persistence, or controlled code execution."
---

# AutoGen Multi-Agent Development

## When to invoke

Use when building AutoGen AgentChat agents, tools, teams, state persistence, or controlled code execution.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect installed autogen packages and API generation, model client, tool schemas, team termination, execution permissions, and cost limits. Identify installed versions, affected callers,
existing tests, and the user's requested behavior before editing.

## Workflow

1. Choose the installed AgentChat/Core API and define agent responsibilities, tool trust boundaries, and bounded termination.
2. Implement asynchronous agents and teams with supported executors, explicit state save/load, and owned resource lifetimes.
3. Check tool validation, multiple handoffs, cancellation, termination, state restore, model-client cleanup, and executor failures.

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
