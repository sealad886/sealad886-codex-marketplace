---
name: analytics-data-analysis
description: "Use when performing exploratory data analysis, cleaning datasets, creating statistical plots, or building reproducible analytics notebooks."
---

# Analytics and Data Analysis

## When to invoke

Use when performing exploratory data analysis, cleaning datasets, creating statistical plots, or building reproducible analytics notebooks.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect data provenance and schema, units, population, missingness, privacy constraints, analysis question, and environment. Identify installed versions, affected callers,
existing tests, and the user's requested behavior before editing.

## Workflow

1. Define metrics and inspect types, row counts, missingness, duplicates, and collection bias before transformation.
2. Apply justified cleaning and analysis with explicit selection and join semantics; preserve a reproducible data lineage.
3. Visualize the relevant comparisons and report uncertainty, assumptions, exclusions, and reproducibility checks.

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
