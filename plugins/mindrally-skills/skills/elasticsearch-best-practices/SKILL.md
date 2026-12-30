---
name: elasticsearch-best-practices
description: "Use when designing Elasticsearch mappings, analysis, queries, pagination, bulk indexing, lifecycle, or cluster performance."
---

# Elasticsearch Best Practices

## When to invoke

Use when designing Elasticsearch mappings, analysis, queries, pagination, bulk indexing, lifecycle, or cluster performance.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect Elasticsearch version/deployment/license, query corpus, mappings/analyzers, shard/data size, security scope, and operational authority. Identify installed versions, affected callers,
existing tests, and the user's requested behavior before editing.

## Workflow

1. Define search relevance and data/update requirements before selecting mappings, analyzers, and shards.
2. Implement bounded queries/aggregations/indexing with explicit error, pagination, and authorization semantics.
3. Check mappings/analyzer tokens and relevance judgments, inspect bulk item errors, and measure resource/latency behavior.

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
