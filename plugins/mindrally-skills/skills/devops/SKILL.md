---
name: devops
description: "Use when implementing DevOps automation, Ansible, Kubernetes, CI/CD, infrastructure, or operational recovery."
---

# DevOps Engineering

## When to invoke

Use when implementing DevOps automation, Ansible, Kubernetes, CI/CD, infrastructure, or operational recovery.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect inventory/account scope, current declarative ownership, runtime/tool versions, secrets, rollout gates, and recovery requirements. Identify installed versions, affected callers,
existing tests, and the user's requested behavior before editing.

## Workflow

1. Trace the existing deployment/automation path and define requested operational behavior with measurable checks.
2. Implement idempotent configuration and bounded scripts using minimum identity/network permissions and controlled artifacts.
3. Validate syntax/plans and safe test environments before any authorized rollout; verify health and recovery explicitly.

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
