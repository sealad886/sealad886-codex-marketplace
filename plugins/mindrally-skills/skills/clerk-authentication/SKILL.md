---
name: clerk-authentication
description: "Use when integrating Clerk authentication, server authorization, organization access, or session handling in Next.js."
---

# Clerk Authentication

## When to invoke

Use when integrating Clerk authentication, server authorization, organization access, or session handling in Next.js.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect Clerk/Next.js versions, router/render/cache mode, middleware or proxy file, claims configuration, resource ownership, and SDK keys. Identify installed versions, affected callers,
existing tests, and the user's requested behavior before editing.

## Workflow

1. Trace server entry points and data access; define authentication plus resource/organization authorization independently.
2. Implement supported provider/middleware and protect every sensitive server action, handler, and data path with runtime validation.
3. Test signed-out, expired, wrong-user/wrong-organization, insufficient-role, redirect, and cache-isolation behavior.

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
