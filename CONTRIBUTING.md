# Contributing

Contributions that make the sealad886 Codex Marketplace or one of its contained plugins clearer, safer, more evidence-driven, or more adaptable are welcome.

All new and updated plugins must remain valid for Codex, GitHub Copilot, and Claude Code.
The repository's [agent instructions](AGENTS.md) define the required catalog,
manifest, MCP, packaging, and verification rules for all three marketplaces.

Explicitly requested Codex-only packages use the validated root-manifest
extension `com.sealad886.marketplace` with `{"clients": ["codex"], "reason": "..."}`.
This is repository catalog policy, not a native host setting. All three clients remain
the default when the extension is absent. The Copilot generator validates all
canonical packages before filtering membership; retain portable manifests and
run all three catalog checks even for an excluded package.

[Worktree Activity](plugins/worktree-activity/README.md) owns a Codex-only skill,
local registry helper, Draft 2020-12 schema, lifecycle contract, and runtime
identity evidence. Run `PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -m unittest
discover -s tests -p 'test_worktree_activity.py' -v`. Its runtime dependency
closure is pinned under the skill's `scripts/requirements.txt`; CI installs it
in a dedicated environment. No records expire and recovery plans never message
or resume conversations. Changing deletion, identity, or synchronization requires
an independent review.

## Choose the owning scope

- Marketplace-level changes own catalog metadata, repository policy, shared CI, issue templates, and cross-plugin documentation.
- Plugin changes belong under the canonical `plugins/<plugin-id>/` package and must follow that plugin's documented contracts and validation workflow.
- Do not create cross-plugin runtime dependencies merely to share prompts, assets, terminology, or implementation details.

Project Delivery, Conversation Visuals, and MLX Optimizer each own their contribution contracts. Use the [Project Delivery guide](plugins/project-delivery/README.md) for lifecycle and routing changes, the [Conversation Visuals guide](plugins/conversation-visuals/README.md) and its [security policy](plugins/conversation-visuals/SECURITY.md) for visual-selection, MCP, provenance, privacy, and consent changes, and the [MLX Optimizer guide](plugins/mlx-optimizer/README.md) for MLX skills, references, scripts, and measurement contracts.

The custom iCloud Mail package is retired from the active catalogs. Its
[package guide](plugins/icloud-mail/README.md) and [security policy](plugins/icloud-mail/SECURITY.md)
document the retained implementation.

Semantic Versioning follows the same release and validation requirements. Its [package guide](plugins/semantic-versioning/README.md) describes native examples, helper contracts, progressive disclosure, and release boundaries. Its catalog entry uses the package in this marketplace checkout so Codex can show its details before installation. Immutable Git tags still identify published releases; validate the package before publishing a new version.

Build Multi-target Tauri Apps follows the same package and release contracts. Its [guide](plugins/build-multi-target-tauri-apps/README.md) and [research ledger](plugins/build-multi-target-tauri-apps/skills/.shared/research.md) define original capability adaptation, target evidence and source freshness. Keep shared references inside its skill tree so the distribution remains self-contained.

The standalone workflow plugins each expose one skill: [Iterating PR Bot Fixes](plugins/iterating-pr-bot-fixes/README.md), [Repository Consolidation](plugins/repo-consolidation/README.md), [Conventional Commit](plugins/conventional-commit/README.md), [Simplify Code](plugins/simplify-code/README.md), [Adversarial Audit](plugins/adversarial-audit/README.md), [Web Research](plugins/web-research/README.md), and [Repository Guidance](plugins/repository-guidance/README.md). Their guides define invocation, prerequisites, authority, outputs, and verification. Keep supporting references and templates beneath the owning skill; another plugin or a sibling skill directory must not be a hidden runtime dependency.

[Event-Driven Job Watcher](plugins/event-driven-job-watcher/README.md) ships one
skill and a standard-library Python helper. Its guide covers portable local
receipts, macOS process attachment, and the optional Codex callback.

[2D Game Design](plugins/2d-game-design/README.md) ships engine-neutral
playtest analysis and local browser export tools. Keep the CSV contract and
runtime assets under its skill tree, and use the [tool guide](plugins/2d-game-design/skills/2d-game-design/references/tools.md)
to document extension points. Run `PYTHONDONTWRITEBYTECODE=1 .venv/bin/python
-m unittest discover -s tests -p 'test_2d_game_design.py' -v` when changing
these tools.

## Camofox Browser source ownership

[Camofox Browser](plugins/camofox-mcp/README.md) is maintained in
[`sealad886/camofox-mcp`](https://github.com/sealad886/camofox-mcp). Make runtime,
setup, skill, asset and version changes there first. After its matching npm
version is published, copy that release's entire `plugin/` directory to
`plugins/camofox-mcp/`, including hidden files. Verify byte parity, package
validation and a clean consumer installation before publishing this marketplace.
The local catalog source keeps the full plugin details visible before install.
Do not create a second server implementation or follow npm latest implicitly.
Claude metadata and installation guidance follow the same upstream-first
release process. Never reuse an existing Camofox plugin version for a changed
package or bump its plugin version ahead of the matching npm release.

Local Translation owns its [package guide](plugins/local-translation/README.md)
and [security policy](plugins/local-translation/SECURITY.md). Its stdlib MCP runtime
supports text and explicit segments through an operator-configured local
Index-Translate runner. Run
`python3 -m unittest discover -s tests -p 'test_local_translation.py' -v`
and `python3 -m unittest discover -s tests -p 'test_local_translation_settings.py' -v`
for behavioral checks. Include inline source transport, temporary-session
lifetime/cleanup, returned content identities, the no-environment settings form,
persistent endpoint/model configuration with no required provenance or locale
registry, explicit earlier-settings backup migration, synthetic model/tokenization
checks, optional sampling/output controls and secret redaction when changing
setup. Verify omitted option defaults, provider payloads, per-segment output caps
and rejected invalid options without weakening completion/review gates. Cover
model-list authentication without saving, static credential-free capability
resources, and caller-owned JSON/schema requests that cannot acquire a fabricated
workbench review or delivery status. Cover masked key retention
through validation errors, authentication/save retries and tool responses,
clearing on screen refresh/close, and absence of unsaved-key persistence across
reloads.
For Index-family guidance, preserve progressive disclosure: role skills own
preparation/handoff obligations, the [common input guide](plugins/local-translation/skills/.shared/references/index-inputs.md)
routes to the selected profile, and profile references own formats/examples and
actual API limits. Keep full language names in caller prompts distinct from job
locale codes. Validate the caller-request JSON examples against public arguments
and actual tokenizer/completion payloads. Cover the narrow
`chat_template_kwargs.enable_thinking` passthrough and rejection of unsupported
keys. Do not claim new conditioning fields, automatic context/query injection or
specialized execution from instructions alone; retain NativeLong's full-profile
transport limitation and separate semantic/constraint review evidence.
The settings suite also covers the native settings/resource and app-only
submission contract. Verify the
actual in-app modal separately from metadata discovery or mocked UI transport.
Use synthetic credentials and isolated profiles, and check that no model turn
or conversation record contains the submitted marker. Retain the packaged UI's
pinned build sources and third-party notices when rebuilding its self-contained
HTML. Rebuild with `node plugins/local-translation/mcp/ui/build.mjs` using
Node.js 20+ and npm. The build installs locked dependencies into a disposable
temporary directory and removes them afterward. The installed runtime must not
download UI scripts or require Node.js.
Never use real user settings or credentials for these tests.
The package has twenty separately discoverable skills:
one coordinator and nineteen specialists. Shared references and templates live
under `skills/.shared/`; role-specific methods stay in the owning skill. Keep the
role directory and packaged discovery count aligned, and verify role loading and
actual handoffs separately from metadata discovery. Agent role instructions,
deterministic tool validation, runner qualification, and human acceptance are
separate evidence; preserve those distinctions when extending the package.

## Mindrally Skills

[Mindrally Skills](plugins/mindrally-skills/README.md) adapts all 265 skills from
the pinned Apache-2.0 upstream source recorded in
`docs/reviews/mindrally-skills/source-inventory.json`. Preserve its license and
modification notices. Keep every upstream skill separately discoverable and
maintain its individual accuracy-review record when technical guidance changes.
Use concise entry points and directly linked, conditional references; do not
copy obsolete API examples or universal style mandates into reference files.
Run `python3 scripts/check_mindrally_skills.py` in addition to the shared package
and catalog checks. This checks coverage and evidence structure, not technical
truth or execution of every framework example. Native discovery and installation
must be verified separately in all three clients with isolated settings.

## Before changing Project Delivery

1. Open or reference an issue when the change affects lifecycle semantics, artifact contracts, compatibility, or safety.
2. Inspect the shared operating model and the owning skill before adding a new concept.
3. Extend the canonical skill or shared reference instead of creating an overlapping skill.
4. Keep the core provider-neutral and independently useful. Integrations may be optional adapters, never hidden dependencies.

## Originality and provenance

Submit original work. Do not copy another plugin's skill text, prompts, code, icons, templates, manifests, or proprietary schemas. Capability-level research may inform a contribution, but the result must be an independently written synthesis that fits the owning plugin's terminology and operating model. Any incorporated third-party code or asset must have a compatible license, retain required notices, and be identified in the pull request.

Do not include credentials, private repository material, personal data, generated session transcripts, downloaded binaries, or another project's branded state.

## Skill contract

Every skill must retain clear answers to:

- when it is invoked;
- what inputs and repository evidence it inspects;
- what workflow and authority boundary it follows;
- what outputs and handoff it produces;
- what evidence completes it; and
- what it must not do.

Prefer a small number of substantial, non-overlapping skills. Update the operating model and templates only for conventions genuinely shared across the lifecycle.

## Copilot catalog and portable components

The Codex catalog at `.agents/plugins/marketplace.json` owns plugin membership
and package paths. Copilot's `.github/plugin/marketplace.json` is derived from
that membership and each current package's `.codex-plugin/plugin.json` identity,
description, and version. After adding, removing, or updating a plugin, regenerate
and check the Copilot catalog:

```bash
python3 scripts/check_copilot_marketplace.py --write
python3 scripts/check_copilot_marketplace.py
```

The write command updates only the Copilot catalog after validating all portable
components. Keep each root `plugin.json` synchronized with its Codex overlay.
Skills live in `skills/<skill>/SKILL.md`. Packages with MCP servers also ship a
root `mcp.json` using the Agent Plugins 1.0 MCP schema, `stdio` transport, and
`${PLUGIN_ROOT}` paths; keep the server names, commands, and entrypoints aligned
with the Codex `.mcp.json`. Codex's `tool_timeout_sec` is client-specific and is
not copied into the portable configuration. Distribution validation retains
both formats. Copilot sources track the selected marketplace checkout, while
Codex's existing `git-subdir` release pins remain independent.

## Claude Code catalog and manifests

The canonical Codex catalog also owns Claude Code membership. Regenerate and
check `.claude-plugin/marketplace.json` with
`PYTHONDONTWRITEBYTECODE=1 .venv/bin/python scripts/check_claude_marketplace.py --write`
and then run the same command without `--write`. Worktree Activity remains
Codex-only; its portable package still passes validation before exclusion.

Each included package has `.claude-plugin/plugin.json` with synchronized common
identity and version metadata. Claude discovers the shared `skills/` directory
automatically. MCP packages declare their existing servers inline in this
manifest using `${CLAUDE_PLUGIN_ROOT}` entrypoint paths. Claude loads the default
`.mcp.json` first and the manifest declaration afterward, so the explicit
same-name servers supply Claude paths while Codex retains its own configuration.
No second skill tree or server runtime is shipped.

Validate both the marketplace and individual packages with
`claude plugin validate . --strict` and
`claude plugin validate plugins/<plugin-id> --strict`. Use an isolated
`CLAUDE_CONFIG_DIR` when adding the local marketplace and installing packages;
inspect `claude plugin list --available --json`, `claude plugin list --json`, and
`claude plugin details <plugin-id>` to distinguish discovery from installation
and loaded components. Never use real mailbox credentials, model endpoints, or
browser profiles for packaging tests. Native host UI, browser setup, and real
mail/model operations require their own acceptance evidence.

Authoritative format and precedence: [Claude plugin manifests](https://code.claude.com/docs/en/plugins-reference)
and [marketplaces](https://code.claude.com/docs/en/plugin-marketplaces).

## Codex display metadata

A plugin has two display surfaces. Keep both useful:

- All catalog packages use root `plugin.json` with the Agent Plugins 1.0 schema
  and OpenAI presentation under `extensions.com.openai.interface`. Keep identity,
  version, and presentation synchronized with the Codex overlay. Portable
  `shortDescription` must contain at most 30 characters.
- `.codex-plugin/plugin.json` → `interface` describes the plugin detail page:
  display name, short and long descriptions, artwork, website, and starter prompts.
- `skills/<skill>/agents/openai.yaml` → `interface` describes an individual skill:
  `display_name`, `short_description`, `brand_color`, and `default_prompt`,
  plus skill-relative `icon_small` and `icon_large` assets.
  These fields use snake case; the plugin manifest uses camel case.
- `README.md` is the full package guide. Include a brief purpose, linked skill
  summaries, useful example requests, prerequisites, and validation instructions.

README banners belong in `assets/readme-banner.png` or `assets/readme-banner.svg`.
The distribution selector includes these optional files without changing the
marketplace icon or logo. Link the banner at the top of the package README with
descriptive alternative text, and follow the package's existing palette and
visual identity. Artwork prompts and provenance belong in `docs/artwork/`.

Display metadata does not replace `SKILL.md` or grant tool permissions. Keep
starter prompts within the skill's authority rules. See OpenAI's
[skill interface requirements](https://developers.openai.com/plugins/deploy/submission-errors).
For Semantic Versioning and the standalone workflow plugins, retain the catalog-local source unless a replacement
passes native pre-install discovery. With `git-subdir`, the current Codex host
returns a cross-repository placeholder before installation; adding skill metadata
does not fix that listing. A local source in a Git-backed marketplace resolves
inside the downloaded marketplace checkout, not a developer-specific directory.
Catalog installs therefore follow the package on the marketplace branch; keep
that package at the intended published version.

Validate `plugin/read` in a fresh Codex home **before installing**: the plugin
should have a display name, descriptions, prompts, existing artwork paths, and
the package's expected skills while `installed` is false: three for Semantic
Versioning and one per standalone workflow plugin. Verify installation and published
package identity separately.

Validate the packaged files and inspect Codex's `skills/list` response after an
isolated installation: the returned `interface` should include the intended
names, descriptions, and prompts. This checks what Codex loads; visual rendering
requires a separate app check.

## Validation

Run from the repository root:

```bash
python3 - <<'PY'
import json
import subprocess

with open(".agents/plugins/marketplace.json", encoding="utf-8") as stream:
    entries = json.load(stream)["plugins"]
for entry in entries:
    package = entry["source"]["path"]
    subprocess.run(["python3", "scripts/check_plugin.py", package, "--layout", "source"], check=True)
    subprocess.run(["python3", "scripts/check_distribution_bundle.py", package], check=True)
PY
python3 scripts/check_semantic_versioning.py
python3 scripts/check_routes.py .
python3 scripts/check_route_receipts.py \
  tests/fixtures/blind-route-observations-v1.3.1.json \
  --root . --allow-subset --allow-historical-annotations
python3 plugins/conversation-visuals/mcp/server.py --self-test
python3 plugins/icloud-mail/mcp/server.py --self-test
python3 scripts/check_marketplace.py .
python3 scripts/check_copilot_marketplace.py .
python3 scripts/check_claude_marketplace.py .
python3 scripts/check_installed_parity.py <prepared-plugin-source> <installed-cache-version-dir>
python3 -m unittest discover -s tests -p 'test_*.py' -v
```

When the Codex Plugin Creator skill is available, also run its manifest validator and validate every changed skill with Skill Creator. Release candidates must pass the pinned HOL scanner workflow with no high or critical finding.

For a portable package, inspect the final archive to confirm root `plugin.json`,
the Codex overlay, the expected skill, and all referenced assets and supporting
files are present. Create one archive per plugin outside the directory being
packaged. Plugin Creator account saves are private account/workspace objects;
they do not publish a GitHub release or submit a public directory listing.

Record exact commands, results, revision, and any checks not run. Static route-contract validation must never be described as proof of interactive agent behavior.

## Pull requests and releases

Use focused Conventional Commits. Explain the problem, user impact, design choice, validation evidence, compatibility, and residual risk in the pull request. Version plugin releases with Semantic Versioning based on the public plugin contract. The marketplace has an independent version and uses stable `marketplace-vX.Y.Z` tags; contained plugin tags and releases do not represent marketplace releases. Only maintainers publish tags and releases.

Follow the current Codex marketplace workflow for the selected source declaration. Keep the package manifest, catalog entry, displayed stable version, and validation expectations coherent in every plugin release. Create the annotated plugin version tag from the exact validated merge commit, and verify the installed plugin in a fresh task before closing the release. Publishing a stable plugin GitHub Release automatically validates that release's source commit, creates the next `marketplace-vX.Y.Z` snapshot tag at that commit, and publishes it as GitHub Latest. If plugin releases overlap, only the newest stable release creates a new snapshot. A retry may finish an existing snapshot owned by its exact plugin release and source commit, while keeping that stale recovery from becoming GitHub Latest. Manual and automatic marketplace publishers share a publication queue. Automatic snapshots reserve versions from existing tags, reuse their own exact source tag on retry, and avoid moving GitHub Latest backward when recovering an older publication. To publish a marketplace-only release, create and push an annotated `marketplace-vX.Y.Z` tag from the exact validated merge commit; the marketplace release workflow runs the full repository validation before publishing it as GitHub Latest.
