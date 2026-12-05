# 2D Game Design

Version **0.2.0**. Design a playable slice, compare playtest outcomes, audit a browser export, or choose where to monetize an original 2D game. The skill and playtest tools work across genres and engines. The browser tools operate on HTML exports and locally served builds.

- [Design tenets](skills/2d-game-design/references/design-tenets.md) pair each principle with an observable failure, a test, and the evidence behind it.
- [CrazyGames launch](skills/2d-game-design/references/crazygames.md) covers Basic and Full Launch, submission QA, metric interpretation, and ad lifecycle tests.
- [Platform comparison](skills/2d-game-design/references/platforms.md) covers Poki, GameDistribution, itch.io, and Steam alongside CrazyGames.
- [Playtest and measurement](skills/2d-game-design/references/playtesting.md) provides a test plan and an example diagnosis from discovery to replay.

## Tools

Use Python 3.10 or newer to run [game_design.py](skills/2d-game-design/scripts/game_design.py) from the installed skill. The [tool guide](skills/2d-game-design/references/tools.md) has runnable commands and the playtest data format.

| Command | Use |
| --- | --- |
| `summarize` | Compare your own playtest scenarios and variants from CSV. Reports counts, denominators, and median timings by build, test conditions, and evidence source. |
| `check-web` | Check the export's HTML entry, file count, and uncompressed size against any budgets you supply. |
| `preview-web` | Play a locally served game in a resizable cross-origin iframe to check focus, controls, and layout. |

Define the player goal and success rule for each scenario. Enter observations manually or export the same columns from your project. The [example playtests](skills/2d-game-design/examples/playtests.csv) include puzzle onboarding and a retry check. Keep gameplay, test drivers, and SDK integrations in their owning projects.

## Use

Invoke the [2D Game Design skill](skills/2d-game-design/SKILL.md) with a concept, a build or repository, or an analytics export. Include the target player or device, platform, and release stage when known.

- “Design a playable slice for my 2D light-routing puzzle. What should I learn from the first playtest?”
- “Compare these two retry tunings using the attached trials. Keep keyboard and gamepad results separate.”
- “Audit this HTML5 build for CrazyGames Basic Launch. Check the iframe and controls, and report which requirements still need evidence.”
- “Compare Poki, GameDistribution, itch.io, and Steam for this game. I want to keep the browser build available on two sites.”

The skill runs on Codex, GitHub Copilot, and Claude Code from the same package. Browsing is needed to confirm current platform rules. Build and device checks depend on the host's available tools and the game's normal run instructions. Platform review, player testing, and revenue each require their own evidence.

## Package validation

Run from the marketplace root using its Python environment.

```sh
PYTHONDONTWRITEBYTECODE=1 .venv/bin/python scripts/check_plugin.py plugins/2d-game-design --layout source
PYTHONDONTWRITEBYTECODE=1 .venv/bin/python scripts/check_distribution_bundle.py plugins/2d-game-design
PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -m unittest discover -s tests -p 'test_2d_game_design.py' -v
```

See the [marketplace contribution guide](https://github.com/sealad886/sealad886-codex-marketplace/blob/main/CONTRIBUTING.md) for catalog checks and isolated client discovery and installation.
