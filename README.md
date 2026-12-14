# Agent plugins by sealad886

[![Validate plugins](https://github.com/sealad886/sealad886-codex-marketplace/actions/workflows/validate.yml/badge.svg)](https://github.com/sealad886/sealad886-codex-marketplace/actions/workflows/validate.yml)
[![HOL Plugin Scanner](https://github.com/sealad886/sealad886-codex-marketplace/actions/workflows/hol-plugin-scanner.yml/badge.svg)](https://github.com/sealad886/sealad886-codex-marketplace/actions/workflows/hol-plugin-scanner.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

Tools for planning and shipping software, reviewing and consolidating Git work, simplifying code, researching the web, managing releases, watching long-running jobs, browsing the web with Camofox, working with visuals, and optimizing MLX on Apple Silicon. Install the plugins you need independently.

Available as a plugin marketplace for **Codex**, **GitHub Copilot**, and **Claude Code**. All
packages expose portable Agent Plugins 1.0 manifests, with Codex presentation
metadata retained separately. Worktree Activity is offered only in the Codex
catalog because it requires native Codex conversation identity.

## Plugins

### [Mindrally Skills](plugins/mindrally-skills/README.md)

[![Mindrally Skills — Focused expertise across your stack.](plugins/mindrally-skills/assets/readme-banner.png)](plugins/mindrally-skills/README.md)

All 265 skills from Mindrally's development library, individually reviewed and
adapted into concise workflows with conditional technical references. Covers
languages, frameworks, native and web applications, APIs, databases, AI,
infrastructure, testing and engineering practices. Skills remain independently
discoverable in Codex, GitHub Copilot, and Claude Code.

**Version:** `0.1.1` · [Skill directory and usage](plugins/mindrally-skills/README.md)
· [Apache-2.0 provenance](plugins/mindrally-skills/NOTICE.md)

### [Camofox Browser](plugins/camofox-mcp/README.md)

[![Camofox Browser — Small fox. Big browser energy.](plugins/camofox-mcp/assets/readme-banner.svg)](plugins/camofox-mcp/README.md)

Give agents a full headless browser with 46 MCP tools, managed server and browser setup, isolated sessions, screenshots, structured extraction, uploads, and downloads. Runs locally on macOS and Linux, or connects to an existing Camofox service.

**Release:** `0.1.7` · [Setup and usage](plugins/camofox-mcp/README.md) · [Runtime source](https://github.com/sealad886/camofox-mcp)

### [Project Delivery](plugins/project-delivery/README.md)

[![Project Delivery — From intent to verified delivery.](plugins/project-delivery/assets/readme-banner.png)](plugins/project-delivery/README.md)

Take work from requirements through implementation, testing, review, and release. Project Delivery adapts the workflow to the size and risk of the task, keeps decisions grounded in the repository, and tracks what has actually been verified.

**Stable release:** `1.5.1` · [Guide and usage](plugins/project-delivery/README.md)

### [Semantic Versioning](plugins/semantic-versioning/README.md)

[![Semantic Versioning — Release intent. Verified versions.](plugins/semantic-versioning/assets/readme-banner.png)](plugins/semantic-versioning/README.md)

Keep version decisions aligned with code changes. Assess release impact, respect the project's existing version owner, and configure or verify release automation. Includes guidance across ten ecosystem families, read-only inspection tools, and GitHub Actions examples for common packaging workflows.

**Release:** `0.1.2` · [Guide and examples](plugins/semantic-versioning/README.md)

### [MLX Optimizer](plugins/mlx-optimizer/README.md)

[![MLX Optimizer — Measure the work. Compress the path.](plugins/mlx-optimizer/assets/readme-banner.png)](plugins/mlx-optimizer/README.md)

Audit, benchmark, and optimize Python MLX code on Apple Silicon. Find performance bottlenecks, compare changes against measured baselines, and check numerical accuracy alongside speed and memory use.

**Stable release:** `0.2.6` · [Guide and requirements](plugins/mlx-optimizer/README.md)

### [Conversation Visuals](plugins/conversation-visuals/README.md)

[![Conversation Visuals — Make ideas easier to understand.](plugins/conversation-visuals/assets/readme-banner.png)](plugins/conversation-visuals/README.md)

Bring useful images, diagrams, and generated visuals into supported Codex and ChatGPT conversations. Choose visuals that help explain the subject, with source attribution and clear disclosure of generated content.

**Version:** `0.1.3` · [Guide and supported capabilities](plugins/conversation-visuals/README.md)

### [Event-Driven Job Watcher](plugins/event-driven-job-watcher/README.md)

Watch a build, test, or batch job through completion without polling. Save the result to a local receipt and optionally resume the originating Codex chat when the job ends.

**Release:** `0.1.1` · [Setup and usage](plugins/event-driven-job-watcher/README.md)

### [Build Multi-target Tauri Apps](plugins/build-multi-target-tauri-apps/README.md)

[![Build Multi-target Tauri Apps — Shared foundations. Native experiences.](plugins/build-multi-target-tauri-apps/assets/readme-banner.png)](plugins/build-multi-target-tauri-apps/README.md)

Build, debug, test and prepare Tauri 2 apps across Windows, Linux, macOS, iOS and Android. Eight skills cover architecture, frontend UX, native integration, IPC security, device QA, performance and distribution, grounded in dated primary-source research.

**Initial package:** `0.1.0` · [Guide and target requirements](plugins/build-multi-target-tauri-apps/README.md)

### [Iterating PR Bot Fixes](plugins/iterating-pr-bot-fixes/README.md)

[![Iterating PR Bot Fixes — Review. Resolve. Verify.](plugins/iterating-pr-bot-fixes/assets/readme-banner.png)](plugins/iterating-pr-bot-fixes/README.md)

Drive a GitHub pull request through bounded review and fix rounds, diagnose failed checks, and refresh evidence after head, base, or merge-queue changes. Retain explicit reviewer outcomes, current-revision merge gates, and resumable cleanup.

**Release:** `0.2.2` · [Guide and review workflow](plugins/iterating-pr-bot-fixes/README.md)

### [Repository Consolidation](plugins/repo-consolidation/README.md)

[![Repository Consolidation — Bring useful work together.](plugins/repo-consolidation/assets/readme-banner.png)](plugins/repo-consolidation/README.md)

Reconcile useful outcomes from scattered branches, worktrees, stashes, and unfinished changes onto the verified default branch. Choose canonical implementations, adapt missing behavior, and prune verified obsolete code, artifacts and residue through focused PRs in series.

**Release:** `0.3.1` · [Guide and reconciliation rules](plugins/repo-consolidation/README.md)

### [Conventional Commit](plugins/conventional-commit/README.md)

[![Conventional Commit — Clear intent. Coherent history.](plugins/conventional-commit/assets/readme-banner.png)](plugins/conventional-commit/README.md)

Turn selected changes into coherent Conventional Commits whose types and scopes fit the behavior and repository automation. Includes a constrained staged-hunk procedure, excluded-work preservation, signing/hooks, and explicit cleanup controls.

**Release:** `0.2.1` · [Guide and commit safety](plugins/conventional-commit/README.md)

### [Simplify Code](plugins/simplify-code/README.md)

[![Simplify Code — Less complexity. Clearer behavior.](plugins/simplify-code/assets/readme-banner.png)](plugins/simplify-code/README.md)

Remove unnecessary layers, simplify state and control flow, and migrate proven callers to their canonical owner. Preserve required behavior, resource lifetimes, evaluation order, and unresolved dynamic or external consumers.

**Release:** `0.2.1` · [Guide and refactoring examples](plugins/simplify-code/README.md)

### [Adversarial Audit](plugins/adversarial-audit/README.md)

[![Adversarial Audit — Find consequential defects with evidence.](plugins/adversarial-audit/assets/readme-banner.png)](plugins/adversarial-audit/README.md)

Investigate system risks through reproducible evidence, bounded failure/recovery experiments, and independent or property-based comparisons. Keep finding validity separate from repair status and drive authorized fixes through verification.

**Release:** `0.2.1` · [Guide and evidence ledger](plugins/adversarial-audit/README.md)

### [Web Research](plugins/web-research/README.md)

[![Web Research — Questions answered. Sources checked.](plugins/web-research/assets/readme-banner.png)](plugins/web-research/README.md)

Research decisions with cited evidence, comparable quantities, and explicit uncertainty. Compare options and sensitivity, refresh an existing brief claim by claim, and check quantitative claims while separating reported figures from calculations.

**Release:** `0.2.1` · [Guide and source evaluation](plugins/web-research/README.md)

### [2D Game Design](plugins/2d-game-design/README.md)

Design and playtest original 2D games. Compare playtest trials, inspect browser exports, and preview games in a resizable iframe. Prepare for CrazyGames Basic or Full Launch and compare monetization on Poki, GameDistribution, itch.io, and Steam.

**Version:** `0.2.0` · [Design tenets, tools, and launch guides](plugins/2d-game-design/README.md)

### [Worktree Activity](plugins/worktree-activity/README.md)

[![Worktree Activity — A thread back to unfinished work.](plugins/worktree-activity/assets/readme-banner.png)](plugins/worktree-activity/README.md)

Keep a route back to the Codex conversation responsible for unfinished worktree
assignments. Preserve tasks, blockers, and verification across interruptions,
then build read-only recovery plans grouped by their original user-facing root.
Ownership remains until that root verifies completion or reconciles explicit
user-authorized cancellation. Includes a local registry helper and versioned
schema; supports multiple owners in one checkout.

**Release:** `0.2.0` · **Codex only** · [Setup and activation](plugins/worktree-activity/README.md)

### [Repository Guidance](plugins/repository-guidance/README.md)

[![Repository Guidance — Engineering rules grounded in your code.](plugins/repository-guidance/assets/readme-banner.png)](plugins/repository-guidance/README.md)

Create or audit repository-specific agent instructions using evidence from the
target checkout. Adapt engineering conventions to its actual package boundaries,
state ownership, contracts, verification commands, and delivery policies.

**Release:** `0.1.1` · [Guide and adaptation method](plugins/repository-guidance/README.md)

### [Local Translation](plugins/local-translation/README.md)

[![Local Translation: coordinated language work across documents](plugins/local-translation/assets/banner.png)](plugins/local-translation/README.md)

Assign a translation coordinator and nineteen separately invocable expert skills,
including translator, independent bilingual reviser, terminologist, editor,
proofreader, quality lead and media specialists. Each subagent loads its role's
working method and exchanges attributed findings and replies. Eleven model-facing
MCP tools support coordinated translation jobs and caller-controlled inference
requests, with optional sampling/output controls. Shared model-family references
guide the roles in preparing native inputs through progressive disclosure. Session job files stay
temporary, and reviewed workbench candidates return to the caller. Native plugin settings open a bundled
configuration modal for connecting an existing Index-Translate runner.

**Version:** `0.6.1` · [Role directory and setup](plugins/local-translation/README.md)

## Install

### Codex

Add the marketplace once:

```bash
codex plugin marketplace add sealad886/sealad886-codex-marketplace --ref main
```

Marketplace releases use their own `marketplace-vX.Y.Z` tags and GitHub releases.
Plugin tags such as `event-driven-job-watcher-v0.1.0` are independent and do not identify a
marketplace release. To install a pinned marketplace version, use its
`marketplace-vX.Y.Z` tag as the `--ref`.

Then install any plugin:

```bash
codex plugin add project-delivery@sealad886-codex-marketplace
codex plugin add semantic-versioning@sealad886-codex-marketplace
codex plugin add mlx-optimizer@sealad886-codex-marketplace
codex plugin add conversation-visuals@sealad886-codex-marketplace
codex plugin add event-driven-job-watcher@sealad886-codex-marketplace
codex plugin add build-multi-target-tauri-apps@sealad886-codex-marketplace
codex plugin add iterating-pr-bot-fixes@sealad886-codex-marketplace
codex plugin add repo-consolidation@sealad886-codex-marketplace
codex plugin add conventional-commit@sealad886-codex-marketplace
codex plugin add simplify-code@sealad886-codex-marketplace
codex plugin add adversarial-audit@sealad886-codex-marketplace
codex plugin add web-research@sealad886-codex-marketplace
codex plugin add worktree-activity@sealad886-codex-marketplace
codex plugin add repository-guidance@sealad886-codex-marketplace
codex plugin add camofox-mcp@sealad886-codex-marketplace
codex plugin add local-translation@sealad886-codex-marketplace
codex plugin add mindrally-skills@sealad886-codex-marketplace
```

To refresh an existing marketplace, run `codex plugin marketplace upgrade sealad886-codex-marketplace`. Start a fresh Codex task after installation. Each plugin's guide covers its requirements and usage.

Most single-skill workflow plugins contain instructions without requiring a local
executor. Event-Driven Job Watcher and Worktree Activity use local Python helpers.
Marketplace installation makes the plugins available in the local client;
cloud use requires a separately available account copy. Each task still needs
the relevant tools, repository access, and authentication. Invoke each skill as
`$<plugin-name>:<skill-name>`; these plugins use the same name for both parts.

### GitHub Copilot

Register the marketplace, then install a supported plugin by its name from the
list above. Worktree Activity is Codex-only and is omitted from the Copilot catalog.

```bash
copilot plugin marketplace add sealad886/sealad886-codex-marketplace
copilot plugin marketplace browse sealad886-codex-marketplace
copilot plugin install project-delivery@sealad886-codex-marketplace
```

Refresh the catalog with
`copilot plugin marketplace update sealad886-codex-marketplace`. For a pinned
marketplace snapshot, register
`sealad886/sealad886-codex-marketplace#marketplace-vX.Y.Z` instead. For local
development, run `copilot plugin marketplace add .` from this checkout.

The Copilot catalog uses repository-relative sources: each plugin comes from the
selected marketplace checkout. Codex retains its own catalog and release pins.
Copilot discovers skills under `skills/` and MCP servers through root `mcp.json`.
Client-specific features still require the relevant host tools; for example,
Conversation Visuals' Codex panels and image generation need a supported host.
Event-Driven Job Watcher can save local receipts in any supported client with
shell access. Automatic chat resumption requires the Codex queue CLI.

The catalog follows GitHub's
[marketplace format](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/plugins-marketplace)
and [plugin reference](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-plugin-reference).

### Claude Code

All plugins except Worktree Activity are available in Claude Code. Add this
marketplace, then install any supported plugin:

```bash
claude plugin marketplace add sealad886/sealad886-codex-marketplace
claude plugin install project-delivery@sealad886-codex-marketplace
claude plugin install mindrally-skills@sealad886-codex-marketplace
```

Use `claude plugin list --available --json` to browse, and
`claude plugin marketplace update sealad886-codex-marketplace` to refresh.
Invoke a skill as `/project-delivery:delivery-orchestrator` or
`/mindrally-skills:python`. The shared skills and runtimes are identical across
clients; `.claude-plugin/plugin.json` supplies Claude's metadata and MCP paths.

For local development, register this checkout with
`claude plugin marketplace add .`. For a pinned snapshot, register
`https://github.com/sealad886/sealad886-codex-marketplace.git#marketplace-vX.Y.Z`.
See the [Claude marketplace guide](https://code.claude.com/docs/en/plugin-marketplaces)
and [plugin manifest reference](https://code.claude.com/docs/en/plugins-reference).

Host features remain client-specific. Claude Code does not supply Codex panels,
ChatGPT media presentation, or native Codex plugin settings. Conversation Visuals
uses available local artifacts or connected tools; Local Translation uses its
file/environment configuration path when the native settings modal is absent.
Camofox installs its matching npm client on the first MCP connection. Browser
setup is a separate step. Event-Driven Job Watcher's automatic
chat resumption requires the Codex queue CLI.

### Retired plugins

The custom iCloud Mail plugin has been retired from the active catalogs. Use
the official iCloud Mail integration in ChatGPT. The [custom plugin source](plugins/icloud-mail/README.md)
and historical marketplace snapshots remain available.

## Contributing and validation

See [CONTRIBUTING.md](CONTRIBUTING.md) for development, validation commands, and release requirements. Plugin source lives under `plugins/`; the catalogs are [Codex marketplace.json](.agents/plugins/marketplace.json), [Copilot marketplace.json](.github/plugin/marketplace.json), and [Claude marketplace.json](.claude-plugin/marketplace.json). CI checks catalog parity, package structure, distribution contents, regression tests, and security scans. Semantic Versioning also includes native example builds and workflow validation.

[Changelog](CHANGELOG.md) · [Report a security issue](SECURITY.md) · [Get support](SUPPORT.md)

## Support this work

[Sponsor on GitHub](https://github.com/sponsors/sealad886) or [buy me a coffee](https://www.buymeacoffee.com/sealad886).

Maintained by sealad886. Marketplace materials are [MIT licensed](LICENSE).
Mindrally Skills retains its [Apache-2.0 license and notices](plugins/mindrally-skills/NOTICE.md).
