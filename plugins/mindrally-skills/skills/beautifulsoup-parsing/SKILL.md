---
name: beautifulsoup-parsing
description: "Use when extracting or navigating HTML/XML using Python BeautifulSoup."
---

# BeautifulSoup HTML Parsing

## When to invoke

Use when extracting or navigating HTML/XML using Python BeautifulSoup.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect saved/authorized markup, encoding, parser/dependency versions, selectors, output schema, and fetch limits. Identify installed versions, affected callers,
existing tests, and the user's requested behavior before editing.

## Workflow

1. Select an explicit installed parser and reproduce the source document structure before defining selectors.
2. Extract typed fields with explicit missing/error policy, correct tree navigation, and bounded URL handling.
3. Test malformed markup, absent fields, nested text, tables, encoding, and changed selectors against local fixtures.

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
