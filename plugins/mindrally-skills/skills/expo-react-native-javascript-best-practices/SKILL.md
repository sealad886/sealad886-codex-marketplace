---
name: expo-react-native-javascript-best-practices
description: "Use when building JavaScript Expo/React Native screens, navigation, lists, images, or native interactions."
---

# Expo React Native JavaScript Best Practices

## When to invoke

Use when building JavaScript Expo/React Native screens, navigation, lists, images, or native interactions.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect Expo SDK/React Native/React versions, navigation stack, native modules, runtime configuration, device targets, and app state. Identify installed versions, affected callers,
existing tests, and the user's requested behavior before editing.

## Workflow

1. Trace navigation and screen/data state, including lifecycle, permissions, offline behavior, and native-module availability.
2. Implement the selected feature with supported Expo modules, accessible native controls, and measured list/image behavior.
3. Run type/lint/unit checks as applicable and exercise keyboard/safe areas, navigation, backgrounding, errors, and target devices.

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
