---
name: deep-learning-pytorch
description: "Use when implementing or debugging PyTorch neural models, training loops, fine-tuning, and inference."
---

# Deep Learning and PyTorch Development

## When to invoke

Use when implementing or debugging PyTorch neural models, training loops, fine-tuning, and inference.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect dataset/split provenance, model/weights/license, tensor shapes/dtypes, actual backend, package versions, metric, and compute budget. Identify installed versions, affected callers,
existing tests, and the user's requested behavior before editing.

## Workflow

1. Establish a baseline, leakage-safe splits, task metrics, and reproducible configuration before training changes.
2. Implement model/data/training or inference boundaries with correct modes, gradients, optimizer state, and device-aware precision.
3. Check finite losses/gradients, held-out quality, reproducibility limits, checkpoint resume, memory, and measured latency/throughput.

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
