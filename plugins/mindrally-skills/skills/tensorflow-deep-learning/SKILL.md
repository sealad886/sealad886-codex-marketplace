---
name: tensorflow-deep-learning
description: "Use when implementing TensorFlow/Keras input pipelines, training, evaluation, callbacks, or serving exports."
---

# TensorFlow and Keras model workflows

## When to invoke

Use when implementing TensorFlow/Keras input pipelines, training, evaluation, callbacks, or serving exports.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect TensorFlow/Keras/backend versions, device support, dataset splits, shapes/dtypes, metric selection, and compute budget.
Check project instructions, local versions, existing code, and available tests.

## Workflow

1. Validate data/labels and leakage-resistant splits before training.
2. Run a small baseline with explicit precision and checkpoint selection.
3. Evaluate frozen choices and smoke-test the exact exported artifact with serving preprocessing.

Read [implementation decisions](references/patterns.md) only for the relevant
API, configuration, or failure-handling detail. Consult primary documentation
for the project's installed major version before adapting an example.

## Outputs and handoff

Return behavior, paths, setup or migration, results, and gaps to the requester or lead.

## Completion evidence

Run bounded shape/loss/finite-gradient checks, selected evaluation, and export reload/inference; report unperformed device or serving acceptance.
Report actual check outcomes; distinguish static review from executed behavior.

## Must not

Do not replace project conventions with arbitrary style preferences, expose
secrets, or introduce dependencies without a task need. Do not publish, deploy,
modify external resources, or run destructive commands without user authority.

---

Adapted from Mindrally/skills and modified by Andrew Cox (2026), under Apache-2.0. See [package notices](../../NOTICE.md).
