---
name: azure
description: "Use when implementing Azure infrastructure, managed identity, Pipelines, monitoring, or AKS workloads."
---

# Azure Cloud Development

## When to invoke

Use when implementing Azure infrastructure, managed identity, Pipelines, monitoring, or AKS workloads.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect Azure resource scope, IaC/pipeline versions, identities, RBAC, network boundaries, availability and cost requirements. Identify installed versions, affected callers,
existing tests, and the user's requested behavior before editing.

## Workflow

1. Review the current resource topology and proposed Bicep/ARM/Terraform plan against requested behavior.
2. Implement configuration, identities, least-privilege access, health signals, and workload-appropriate deployment controls.
3. Validate configuration and plans locally; test authorized environments with explicit identity, rollout, and recovery evidence.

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
