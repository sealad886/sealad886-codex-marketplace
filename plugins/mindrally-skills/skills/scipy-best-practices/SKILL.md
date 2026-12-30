---
name: scipy-best-practices
description: "Use when implementing SciPy optimization, interpolation, integration, linear algebra, statistics, or signal processing."
---

# SciPy numerical methods

## When to invoke

Use when implementing SciPy optimization, interpolation, integration, linear algebra, statistics, or signal processing.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect SciPy/NumPy versions, mathematical model, units, array shapes, tolerances, data assumptions, and reference solutions.
Check project instructions, local versions, existing code, and available tests.

## Workflow

1. Choose a numerical method matching smoothness, constraints, structure, and error budget.
2. Implement explicit bounds/tolerances and inspect solver diagnostics.
3. Compare against analytical or trusted reference cases and assess stability and sensitivity.

Read [implementation decisions](references/patterns.md) only for the relevant
API, configuration, or failure-handling detail. Consult primary documentation
for the project's installed major version before adapting an example.

## Outputs and handoff

Return behavior, paths, setup or migration, results, and gaps to the requester or lead.

## Completion evidence

Run reference-solution and failure cases using justified absolute/relative tolerances; report convergence and numerical limitations.
Report actual check outcomes; distinguish static review from executed behavior.

## Must not

Do not replace project conventions with arbitrary style preferences, expose
secrets, or introduce dependencies without a task need. Do not publish, deploy,
modify external resources, or run destructive commands without user authority.

---

Adapted from Mindrally/skills and modified by Andrew Cox (2026), under Apache-2.0. See [package notices](../../NOTICE.md).
