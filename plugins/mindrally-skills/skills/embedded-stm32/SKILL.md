---
name: embedded-stm32
description: "Use when implementing STM32 HAL peripherals, DMA, interrupts, RTOS coordination, memory, or firmware diagnostics."
---

# Embedded STM32 / HAL Development

## When to invoke

Use when implementing STM32 HAL peripherals, DMA, interrupts, RTOS coordination, memory, or firmware diagnostics.

## Inputs and evidence

Coordination-only leads delegate. Executors check local rules and diffs, preserving staging and unrelated work.

Inspect exact MCU/board/HAL version, schematic/clock tree, CubeMX .ioc, IRQ priorities, DMA memory/cache ownership, and hardware access authority. Identify installed versions, affected callers,
existing tests, and the user's requested behavior before editing.

## Workflow

1. Trace peripheral ownership and generated/user-code boundaries; define timing and data-transfer invariants.
2. Implement bounded HAL operations and minimal ISRs with safe DMA/CPU handoff, error handling, and cache synchronization.
3. Build/link and test pure logic on host, then verify timing, overrun/recovery, reset/low-power and watchdog behavior on authorized hardware.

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
