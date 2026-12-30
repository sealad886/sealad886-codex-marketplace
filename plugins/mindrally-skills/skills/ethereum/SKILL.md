---
name: ethereum
description: "Use when implementing or reviewing Ethereum Solidity contracts, OpenZeppelin integrations, upgrades, or tests."
---

# Ethereum Development

## When to invoke

Use when implementing or reviewing Ethereum Solidity contracts, OpenZeppelin integrations, upgrades, or tests.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect compiler/chain/EVM/library versions, storage layout, permissions, token semantics, economic invariants, and deployment authority. Identify installed versions, affected callers,
existing tests, and the user's requested behavior before editing.

## Workflow

1. Define assets/roles/state transitions and threat assumptions before contract changes.
2. Implement version-correct interfaces and explicit authorization, reentrancy, arithmetic and external-call handling.
3. Compile and test invariants, adversarial calls, fuzz/property cases, upgrade layout and gas constraints before any authorized deployment.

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
