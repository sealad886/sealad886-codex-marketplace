---
name: cypress
description: "Use when writing or diagnosing Cypress component or end-to-end tests, sessions, network assertions, or flaky workflows."
---

# Cypress Testing Best Practices

## When to invoke

Use when writing or diagnosing Cypress component or end-to-end tests, sessions, network assertions, or flaky workflows.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect Cypress version/configuration, user behavior, selectors, state reset, network contracts, credentials, and test environment. Identify installed versions, affected callers,
existing tests, and the user's requested behavior before editing.

## Workflow

1. Define a user-observable outcome and independent setup using controlled test data.
2. Queue Cypress commands with retryable assertions and synchronize on meaningful UI/network conditions.
3. Run the test alone and in its suite; inspect failures, session restoration, cleanup, and artifacts without hiding flakiness.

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
