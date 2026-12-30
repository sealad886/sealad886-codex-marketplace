---
name: electron-development
description: "Use when implementing Electron windows, preload bridges, IPC, native modules, updates, or desktop packaging."
---

# Electron Development Guidelines

## When to invoke

Use when implementing Electron windows, preload bridges, IPC, native modules, updates, or desktop packaging.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect Electron/Node/Chromium versions, main/preload/renderer code, trusted origins, permissions, target platforms, and update/signing configuration. Identify installed versions, affected callers,
existing tests, and the user's requested behavior before editing.

## Workflow

1. Trace each privileged action from renderer through preload to main and define narrow allowed operations.
2. Implement isolated/sandboxed windows, typed validated IPC, owned listeners/resources, and explicit file/navigation permissions.
3. Check hostile IPC senders/paths, window lifecycle, renderer compromise boundaries, native ABI and signed packaged behavior.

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
