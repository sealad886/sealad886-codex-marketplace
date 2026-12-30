---
name: cheerio-parsing
description: "Use when parsing or extracting HTML/XML with Cheerio in Node.js."
---

# Cheerio HTML Parsing

## When to invoke

Use when parsing or extracting HTML/XML with Cheerio in Node.js.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect Node/Cheerio versions, document encoding/parser options, selectors, schema, and authorized fetch boundaries. Identify installed versions, affected callers,
existing tests, and the user's requested behavior before editing.

## Workflow

1. Load a local fixture with explicit HTML/document versus XML/fragment behavior.
2. Extract validated fields with deliberate missing-value, URL, and numeric handling.
3. Test malformed and absent markup, document changes, table shape, pagination, and fetch failures.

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
