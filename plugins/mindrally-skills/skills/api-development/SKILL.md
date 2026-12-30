---
name: api-development
description: "Use when designing or implementing HTTP APIs in Go net/http or NestJS TypeScript."
---

# API Development

## When to invoke

Use when designing or implementing HTTP APIs in Go net/http or NestJS TypeScript.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect the API contract, Go or NestJS version, handlers/controllers, validation, authentication, and persistence boundaries. Identify installed versions, affected callers,
existing tests, and the user's requested behavior before editing.

## Workflow

1. Identify request/response schemas, error semantics, ownership checks, and compatibility requirements for the changed endpoint.
2. Implement the selected Go handler or NestJS controller/service boundary with bounded parsing and explicit validation.
3. Verify success, malformed/oversized input, denied access, resource absence, cancellation, and documented response contracts.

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
