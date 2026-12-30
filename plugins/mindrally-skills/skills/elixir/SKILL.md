---
name: elixir
description: "Use when implementing Elixir/Phoenix contexts, OTP processes, Ecto data access, LiveView, or error handling."
---

# Elixir

## When to invoke

Use when implementing Elixir/Phoenix contexts, OTP processes, Ecto data access, LiveView, or error handling.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect Elixir/OTP/Phoenix versions, process/supervision design, public return contracts, Ecto constraints, and existing UI/auth choices. Identify installed versions, affected callers,
existing tests, and the user's requested behavior before editing.

## Workflow

1. Define expected failures and process/state ownership before changing functions or supervision.
2. Implement idiomatic pattern matching, context APIs, validated data, and bounded asynchronous work.
3. Run formatter and ExUnit plus relevant transaction/concurrency/LiveView checks, including recovery behavior.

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
