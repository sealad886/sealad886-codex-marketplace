---
name: blockchain
description: "Use when working on CosmWasm/Cosmos contracts, storage, migration, or IBC cross-chain messages."
---

# Blockchain Development

## When to invoke

Use when working on CosmWasm/Cosmos contracts, storage, migration, or IBC cross-chain messages.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect chain and CosmWasm versions, entrypoints, message schemas, authorization, funds, storage layout, and IBC channel semantics. Identify installed versions, affected callers,
existing tests, and the user's requested behavior before editing.

## Workflow

1. Define deterministic state transitions, access/funds checks, and upgrade authority before changing contract logic.
2. Implement typed storage and version-correct entrypoints with idempotency and cross-chain acknowledgement/timeout handling.
3. Run contract/integration tests for invalid senders, replay, partial failure, gas bounds, migrations, and IBC lifecycle.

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
