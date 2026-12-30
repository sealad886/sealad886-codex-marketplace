---
name: esbuild-bundler
description: "Use when configuring esbuild entries, loaders, targets, splitting, plugins, watch/serve, or production output."
---

# esbuild Bundler

## When to invoke

Use when configuring esbuild entries, loaders, targets, splitting, plugins, watch/serve, or production output.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect esbuild version, package module type, TypeScript config, runtime/browser targets, dependency externals, and intended public bundle inputs. Identify installed versions, affected callers,
existing tests, and the user's requested behavior before editing.

## Workflow

1. Define entry/output/platform/format and inspect which files, dependencies, and environment values enter the bundle.
2. Implement version-correct context/build options and narrow plugins without embedding secrets or unsupported runtime assumptions.
3. Run separate type checks and inspect/test emitted artifacts, source maps, runtime loading, and watch-context cleanup.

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
