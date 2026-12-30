---
name: computer-vision-opencv
description: "Use when building OpenCV image/video processing, feature matching, detection, tracking, or neural vision pipelines."
---

# Computer Vision and OpenCV Development

## When to invoke

Use when building OpenCV image/video processing, feature matching, detection, tracking, or neural vision pipelines.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect image/video formats, dtype/range/color order, model preprocessing, OpenCV build capabilities, devices, and expected outputs. Identify installed versions, affected callers,
existing tests, and the user's requested behavior before editing.

## Workflow

1. Validate decoding, geometry, channels, timestamps, and color/range contracts before choosing algorithms.
2. Implement the selected filtering, transformation, matching/detection/tracking, or model path with owned resources.
3. Check known images and malformed inputs, geometric/box conversions, video failure handling, and measured accuracy/performance.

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
