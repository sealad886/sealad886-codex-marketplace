---
name: data-analysis-jupyter
description: "Use when building or auditing an executed Jupyter analysis notebook with pandas, NumPy, and statistical plots."
---

# Data Analysis and Jupyter Notebook Development

## When to invoke

Use when building or auditing an executed Jupyter analysis notebook with pandas, NumPy, and statistical plots.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect data provenance/schema/units, analysis question, missingness, joins, notebook kernel/environment, and intended outputs. Identify installed versions, affected callers,
existing tests, and the user's requested behavior before editing.

## Workflow

1. Define the question and inspect types, ranges, missingness, duplicates, datetime zones, and sample composition.
2. Apply justified transformations and aggregation with explicit shape/index/grouping and missing-data policies.
3. Execute reproducibly and validate summaries/plots against sanity checks, assumptions, and source counts.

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
