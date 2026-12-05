# Local tools and extension points

Run the bundled [command-line tool](../scripts/game_design.py) with Python 3.10+
from your game project. Use the copy under the installed skill directory.
All three commands use Python's standard library.

```sh
game_design=/path/to/skills/2d-game-design/scripts/game_design.py
python3 "$game_design" summarize playtests.csv
python3 "$game_design" check-web ./export --entry index.html
python3 "$game_design" preview-web http://127.0.0.1:8080/index.html --width 821 --height 462
```

## Playtest CSV

Use a separate CSV per game. Record one row per scenario trial. Define the
setup, eligibility rule, success condition, and timing start and stop in the
test plan. The same definitions must apply to every variant in a comparison.
The [example CSV](../examples/playtests.csv) shows a puzzle onboarding comparison
and an action game's retry check. The data is illustrative.

| Column | Meaning |
| --- | --- |
| `scenario` | Stable label for a player goal or QA case. |
| `build` | Exact revision, build ID, or other immutable identifier. |
| `variant` | Setting under test, such as `wide-camera`, or `baseline`. |
| `context` | Comparable conditions, such as input, device, viewport, and network. |
| `source` | `human` for an actual human participant, `automated` for scripted checks, or `simulated` for modeled play. |
| `outcome` | `pass`, `fail`, or `ineligible` according to the scenario's rules. |
| `elapsed_ms` | Optional whole milliseconds between the agreed boundaries. Leave blank when unmeasured or ineligible. |

Use UTF-8 with a header. Additional columns are ignored, so projects can keep
their own test IDs or measurement fields. Keep player identities out of the
export. An ineligible trial had a measured reason for exclusion. Record gaps
in test coverage separately.

`summarize` returns JSON with `format_version: 1`. It keeps each combination of
scenario, build, variant, context, and evidence source separate. Pass rate is
passes divided by passes plus failures, or `null` when no trial is eligible.
Median times and the number of timed trials are reported for passes and
failures separately. Compare the counts before interpreting small samples.
For experiment design and guardrails, use [playtest and measurement](playtesting.md).

To add an engine or analytics source, map its evidence to these columns in the
game project. For example, an engine test can record when a checkpoint accepts
input again, while a researcher can enter a player's first unaided success
from a paper observation sheet. One game can use both sources with independent
cohorts. Keep custom event names, adapters, and tuning controls in the game
project and review the mapping against a real trial before aggregating data.

## Browser export checks

`check-web` accepts a finished export directory and a relative HTML entry.
It reports the number of files, uncompressed bytes, and largest files. Use
`--max-files` and `--max-bytes` for the current target's applicable limits. The
default entry is `index.html`. The command exits with status 1 when the entry
is missing or a supplied budget is exceeded, and status 2 on invalid inputs.
The inventory includes regular files other than `.DS_Store` and rejects
symlinks and special files. Measure compressed or initial transfer size using
the actual upload or a browser network trace as appropriate.

For `preview-web`, start the normal local export server first. Keep its
engine-specific asset headers, caching, and startup settings. Open the URL
printed by the tool in an isolated browser profile. Resize the frame without
reloading it to check layout, focus, and state. Verify the frame dimensions,
visible controls, and actual interaction, and check the frame's console and
network activity. Press Ctrl+C to close the preview server. The exported game
continues to use its own server.

The wrapper supplies a separate loopback origin and a configurable viewport.
Test platform SDKs, permission policies, account behavior, ad callbacks, and
cross-origin isolation under the intended host. Use physical devices for
touch, performance, or audio-interruption claims. For CrazyGames, check the
current [technical requirements](https://docs.crazygames.com/requirements/technical/)
and [supported iframe sizes](https://docs.crazygames.com/requirements/gameplay/),
then use the [launch guide](crazygames.md) for the stage-specific checks.
