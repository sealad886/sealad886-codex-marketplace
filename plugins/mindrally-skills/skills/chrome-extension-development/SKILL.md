---
name: chrome-extension-development
description: "Use when building Manifest V3 Chrome extensions, content scripts, service workers, popups, messaging, or storage."
---

# Chrome Extension Development

## When to invoke

Use when building Manifest V3 Chrome extensions, content scripts, service workers, popups, messaging, or storage.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect Chrome minimum version, manifest permissions/host matches, execution contexts, data flow, and store requirements. Identify installed versions, affected callers,
existing tests, and the user's requested behavior before editing.

## Workflow

1. Define responsibilities and trust boundaries between page, content script, worker, and extension UI.
2. Implement least-privilege manifest configuration, persistent state, validated messages, and lifecycle-safe event handling.
3. Load an isolated unpacked package and verify worker restarts, permissions, concurrency, navigation, CSP, and UI behavior.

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
