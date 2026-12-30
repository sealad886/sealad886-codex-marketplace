---
name: google-adk
description: "Use when building Google ADK agents, typed tools, workflow orchestration, sessions/state, artifacts, memory or evaluations."
---

# Google Agent Development Kit (ADK)

## When to invoke

Use when building Google ADK agents, typed tools, workflow orchestration, sessions/state, artifacts, memory or evaluations.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect installed google-adk generation and model provider, tool authority, runner/services, session identity, eval contract and compute/data limits. Identify installed versions, affected callers,
existing tests, and the user's requested behavior before editing.

## Workflow

1. Define agent responsibilities and choose supported LLM/workflow APIs with bounded iterations, cost and side effects.
2. Implement validated tools and managed state/events/artifacts with explicit user/session isolation and resource lifetimes.
3. Evaluate meaningful task/tool outcomes and failures, state persistence, cancellation and authorization before authorized deployment.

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
