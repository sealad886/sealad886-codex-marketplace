---
name: 2d-game-design
description: Design, prototype, playtest, or audit original 2D video games and evaluate their launch and monetization fit. Use for core loops, first-session onboarding, game feel, level progression, accessibility, playtest comparisons, browser export checks, CrazyGames Basic or Full Launch, portal ads, licensing, or premium indie releases.
---

# 2D Game Design

## When to invoke

Use for a design decision, a playable build review, interpretation of player data, or a launch and revenue decision for an original 2D game.

## Inputs and evidence

A coordination-only lead assigns the build and playtest question. The executor reports the observed play session separately from design hypotheses.

Identify the player and intended experience, genre, core action, input and device targets, engine or build, and release stage. Inspect supplied artifacts and the actual run instructions, build, input mappings, opening level, retry path, and player data as relevant. Proceed with stated assumptions where details are missing.

Work through the game's existing inputs, scene or level format, run commands, and test tools. Define scenarios in player terms and use engine-specific implementation where the project requires it. A scenario can describe a puzzle action, a timing window, a menu interaction, save recovery, or any other observable behavior.

## Workflow

Read [design tenets](references/design-tenets.md) for design hypotheses and evidence. Open only the additional references needed for the decision.

- **Concept or prototype.** Specify the repeatable player choice, the immediate consequence, the first learnable success, and the reason to try again. Scope a playable slice with a safe introduction, a variation that tests understanding, and a complete success or failure and retry. List what the slice will let the team decide before producing more content.
- **Build or playtest review.** Follow the real entry point, then play the first attempt, fail or complete it, retry, and return to saved progress where applicable. Reproduce the main problem with the actual inputs and viewport. Use [playtest and measurement](references/playtesting.md) for cold-start, readability, performance, and experiments. When comparing variants, define the same setup, eligible trial, success rule, timing boundary, and guardrail before collecting observations. Aggregate comparable trials with `summarize` from the [local tools](references/tools.md). Report the exact build, device or simulation, actions, and observed result.
- **Browser export.** Run `check-web` on the final export directory and pass any size or file-count budgets for the target. Start the game's documented local server and run `preview-web` against its URL. Exercise the actual build in the iframe at target sizes and inspect the console, network, focus, first controllable state, resize, and return to play where applicable. Use the normal device and engine tools for downloadable builds.
- **CrazyGames launch.** Read [CrazyGames launch](references/crazygames.md). Identify Basic or Full Launch from the supplied evidence. Verify each applicable rule in current official docs and check the matching build. Trace the first controllable state and any SDK events before drawing conclusions from the portal's numbers.
- **Platform or business-model choice.** Read [platform comparison](references/platforms.md) and the official docs for the shortlisted platforms. Compare player fit, build and QA effort, actual revenue mechanism, contract conflicts, and the cheapest useful evidence to gather next. If cash terms are unknown, leave them unknown or show clearly labeled scenarios.

## Outputs and handoff

Return a concise design brief, prioritized findings, or a launch decision as requested. Explain what the player sees, does, and learns. Name the largest observed blocker or highest-risk assumption, its likely effect, and the smallest change or experiment that can resolve it. Tie it to a specific level, screen, build, or launch funnel step. Show tradeoffs by genre and input. A short puzzle, a precision action game, and a premium narrative game can have different successful sessions.

## Completion evidence

- Give a test with a setup, observable pass condition or metric and denominator, and a decision the result would change. Use the real build and relevant host or device when available. Record the result against the specified build and device and mark unverified coverage.
- Mark each finding as observed or hypothesized. For platform work, label official requirements, platform guidance, and project targets. Refresh time-sensitive claims in primary sources and cite links near those claims with the checked date. If live sources are unavailable, identify the dated snapshot and mark affected rules unverified.

## Must not

Keep implementation within the user's scope and seek authorization before uploads, terms acceptance, purchases, or live release changes. Require dashboard or contractual evidence for platform acceptance and commercial claims. Use original or authorized assets and omit secrets and personal data from test artifacts.
