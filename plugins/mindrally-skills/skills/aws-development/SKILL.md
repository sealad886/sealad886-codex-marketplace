---
name: aws-development
description: "Use when implementing AWS Lambda, SAM/CDK infrastructure, DynamoDB access, API Gateway, or Step Functions."
---

# AWS Development Best Practices

## When to invoke

Use when implementing AWS Lambda, SAM/CDK infrastructure, DynamoDB access, API Gateway, or Step Functions.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect runtime/architecture compatibility, IaC ownership, event source semantics, IAM policies, access patterns, quotas, and authorized account. Identify installed versions, affected callers,
existing tests, and the user's requested behavior before editing.

## Workflow

1. Inspect the service contract and infrastructure diff; choose runtime, architecture, capacity, and workflow type from evidence.
2. Implement least-privilege access, input validation, idempotent processing, bounded retries, and redacted observability.
3. Validate IaC and unit contracts locally; perform authorized integration checks separately and report cost/runtime limits.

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
