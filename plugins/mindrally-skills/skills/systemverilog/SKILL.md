---
name: systemverilog
description: "Use when implementing SystemVerilog modules, sequential/combinational logic, CDC, memory inference, assertions, or timing closure."
---

# SystemVerilog RTL and verification

## When to invoke

Use when implementing SystemVerilog modules, sequential/combinational logic, CDC, memory inference, assertions, or timing closure.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect target FPGA/ASIC technology, synthesis/simulator versions, clocks/resets, timing constraints, interfaces, and resource/latency goals.
Check project instructions, local versions, existing code, and available tests.

## Workflow

1. Define clock/reset domains and cycle-accurate interface behavior.
2. Implement synthesizable RTL with appropriate assignments, inference templates, and CDC structures.
3. Run lint/simulation/assertions and inspect synthesis, timing, CDC, and resource evidence.

Read [implementation decisions](references/patterns.md) only for the relevant
API, configuration, or failure-handling detail. Consult primary documentation
for the project's installed major version before adapting an example.

## Outputs and handoff

Return behavior, paths, setup or migration, results, and gaps to the requester or lead.

## Completion evidence

Run supported simulation/lint and relevant synthesis/timing/CDC checks; identify untested silicon/board behavior and unproven constraints.
Report actual check outcomes; distinguish static review from executed behavior.

## Must not

Do not replace project conventions with arbitrary style preferences, expose
secrets, or introduce dependencies without a task need. Do not publish, deploy,
modify external resources, or run destructive commands without user authority.

---

Adapted from Mindrally/skills and modified by Andrew Cox (2026), under Apache-2.0. See [package notices](../../NOTICE.md).
