---
name: gcp-development
description: "Use when implementing Google Cloud Run/functions, Firestore, BigQuery, Storage, Terraform, IAM, or operational telemetry."
---

# GCP Development Best Practices

## When to invoke

Use when implementing Google Cloud Run/functions, Firestore, BigQuery, Storage, Terraform, IAM, or operational telemetry.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect target projects/regions, service/runtime/SDK generations, IaC/state ownership, IAM identities, data policies, limits and cost authority. Identify installed versions, affected callers,
existing tests, and the user's requested behavior before editing.

## Workflow

1. Define workload/data contracts and inspect existing infrastructure plans, service identity, rollout and recovery requirements.
2. Implement bounded runtime/data access, least privilege, explicit consistency/idempotency, safe secrets and observability.
3. Validate source/IaC locally and perform authorized emulator/hosted tests separately with revision, data and cost evidence.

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
