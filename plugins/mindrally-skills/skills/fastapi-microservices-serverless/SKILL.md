---
name: fastapi-microservices-serverless
description: "Use when deploying or adapting FastAPI services to serverless gateways, stateless scaling, or distributed workloads."
---

# FastAPI Microservices Serverless

## When to invoke

Use when deploying or adapting FastAPI services to serverless gateways, stateless scaling, or distributed workloads.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect FastAPI/Starlette/Pydantic versions, ASGI adapter/runtime, request/time limits, connection model, auth propagation, and telemetry. Identify installed versions, affected callers,
existing tests, and the user's requested behavior before editing.

## Workflow

1. Define stateless request behavior and verify the provider ASGI/lifespan and background-work contract.
2. Implement bounded I/O, external state only where required, application authorization, and safe retry/idempotency behavior.
3. Test gateway paths/headers, cold starts, concurrency/pool limits, timeouts, and observability without claiming local tests prove hosted behavior.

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
