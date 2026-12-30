---
name: firebase-development
description: "Use when implementing Firebase Firestore, Authentication, Functions, Storage, offline state, or security rules."
---

# Firebase Development

## When to invoke

Use when implementing Firebase Firestore, Authentication, Functions, Storage, offline state, or security rules.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect Firebase/client/Admin SDK versions, environment/project identity, database mode, rules/IAM, auth claims, queries, and emulator setup. Identify installed versions, affected callers,
existing tests, and the user's requested behavior before editing.

## Workflow

1. Define user/resource ownership and document/query/storage authorization before data flow changes.
2. Implement supported client/server APIs, bounded indexed access, transactional invariants and explicit offline/retry semantics.
3. Test rules with authenticated/anonymous/wrong-owner fixtures and verify actual server IAM, functions and device/offline behavior separately.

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
