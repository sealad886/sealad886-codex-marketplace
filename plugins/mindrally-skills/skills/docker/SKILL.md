---
name: docker
description: "Use when building or diagnosing Docker images, Compose services, container security, networking, or persistent data."
---

# Docker Development

## When to invoke

Use when building or diagnosing Docker images, Compose services, container security, networking, or persistent data.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect Docker/Compose version, Dockerfile stages, base image/digest, build context, runtime user, mounts, ports, and target architecture. Identify installed versions, affected callers,
existing tests, and the user's requested behavior before editing.

## Workflow

1. Define image/runtime inputs and inspect what enters each build layer and mounted directory.
2. Implement reproducible builds and least-privilege runtime configuration with explicit health, signal, and persistence behavior.
3. Build and run the intended architecture, verify startup/failure/shutdown, image contents, dependency readiness, and data retention.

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
