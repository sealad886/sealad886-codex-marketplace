# 2D Game Design

Version **0.1.0**. Use this skill to plan a playable 2D prototype, audit a build, interpret playtest or launch data, or choose where to monetize a game. It serves original browser and downloadable games across genres and engines.

- [Design tenets](skills/2d-game-design/references/design-tenets.md) pair each principle with an observable failure, a test, and the evidence behind it.
- [CrazyGames launch](skills/2d-game-design/references/crazygames.md) covers Basic and Full Launch, submission QA, metric interpretation, and ad lifecycle tests.
- [Platform comparison](skills/2d-game-design/references/platforms.md) covers Poki, GameDistribution, itch.io, and Steam alongside CrazyGames.
- [Playtest and measurement](skills/2d-game-design/references/playtesting.md) provides a test plan and an example diagnosis from discovery to replay.

## Use

Invoke the [2D Game Design skill](skills/2d-game-design/SKILL.md) with a concept, a build or repository, or an analytics export. Include the target player or device, platform, and release stage when known.

- “Design a playable slice for my 2D light-routing puzzle. What should I learn from the first playtest?”
- “Audit this HTML5 build for CrazyGames Basic Launch. Check the iframe and controls, and report which requirements still need evidence.”
- “Compare Poki, GameDistribution, itch.io, and Steam for this game. I want to keep the browser build available on two sites.”

The skill runs on Codex, GitHub Copilot, and Claude Code from the same package. Browsing is needed to confirm current platform rules. Build and device checks depend on the host's available tools and the game's normal run instructions. Platform review, player testing, and revenue each require their own evidence.

## Package validation

Run from the marketplace root using its Python environment.

```sh
PYTHONDONTWRITEBYTECODE=1 .venv/bin/python scripts/check_plugin.py plugins/2d-game-design --layout source
PYTHONDONTWRITEBYTECODE=1 .venv/bin/python scripts/check_distribution_bundle.py plugins/2d-game-design
```

See the [marketplace contribution guide](https://github.com/sealad886/sealad886-codex-marketplace/blob/main/CONTRIBUTING.md) for catalog checks and isolated client discovery and installation.
