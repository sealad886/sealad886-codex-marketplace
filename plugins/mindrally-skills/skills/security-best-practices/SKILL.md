---
name: security-best-practices
description: "Use when reviewing or implementing input handling, authorization, secrets, sessions, injection defenses, or backend security controls."
---

# Secure application boundaries

## When to invoke

Use when reviewing or implementing input handling, authorization, secrets, sessions, injection defenses, or backend security controls.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect trust boundaries, threat model, auth/session design, data sensitivity, database APIs, logs, and existing security policy.
Check project instructions, local versions, existing code, and available tests.

## Workflow

1. Trace untrusted input to sensitive reads/writes and output contexts.
2. Apply established validation, parameterization, authorization, and secret primitives.
3. Verify concrete misuse cases and report residual risk with supporting evidence.

Read [implementation decisions](references/patterns.md) only for the relevant
API, configuration, or failure-handling detail. Consult primary documentation
for the project's installed major version before adapting an example.

## Outputs and handoff

Return behavior, paths, setup or migration, results, and gaps to the requester or lead.

## Completion evidence

Run focused negative tests for authorization, input/output contexts, CSRF/session boundaries, and sensitive-log exposure; separate findings from hypothetical hardening.
Report actual check outcomes; distinguish static review from executed behavior.

## Must not

Do not replace project conventions with arbitrary style preferences, expose
secrets, or introduce dependencies without a task need. Do not publish, deploy,
modify external resources, or run destructive commands without user authority.

---

Adapted from Mindrally/skills and modified by Andrew Cox (2026), under Apache-2.0. See [package notices](../../NOTICE.md).
