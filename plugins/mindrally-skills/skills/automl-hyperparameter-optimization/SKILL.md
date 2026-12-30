---
name: automl-hyperparameter-optimization
description: "Use when designing or running bounded AutoML and hyperparameter searches with Optuna, Ray Tune, PyCaret, or forecasting tools."
---

# AutoML and Hyperparameter Optimization

## When to invoke

Use when designing or running bounded AutoML and hyperparameter searches with Optuna, Ray Tune, PyCaret, or forecasting tools.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect target metric, baseline, data/split provenance, leakage risks, training loop, compute budget, and package versions. Identify installed versions, affected callers,
existing tests, and the user's requested behavior before editing.

## Workflow

1. Fix the evaluation metric, split strategy, untouched test data, and baseline before defining the search.
2. Fit preprocessing inside folds and run a domain-informed conditional search with trial, time, and resource bounds.
3. Refit the selected configuration and report baseline comparison, uncertainty, search cost, and untouched evaluation.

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
