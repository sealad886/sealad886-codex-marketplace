---
name: graalvm
description: "Use when building or diagnosing GraalVM native images, reachability metadata, framework AOT, or native performance."
---

# GraalVM

## When to invoke

Use when building or diagnosing GraalVM native images, reachability metadata, framework AOT, or native performance.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect GraalVM/JDK/framework/plugin versions, target OS/architecture/libc, dynamic features, build/runtime config, and deployment requirements. Identify installed versions, affected callers,
existing tests, and the user's requested behavior before editing.

## Workflow

1. Identify closed-world/reflection/resource/proxy/JNI requirements and use the framework current AOT build path.
2. Configure only necessary metadata and safe initialization, then build with the target toolchain and owned resources.
3. Test the actual native binary for critical code paths, TLS/resources/serialization, configuration changes, and measured startup/memory/throughput.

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
