# Playtest and measurement

## Run a focused test

1. State the intended player, device, first meaningful action, first success, and the decision under test. Record the build or revision, source of the build, browser or device, input, viewport, release stage, and network or cache state. Use fresh storage for the first run and the same storage for the return test.
2. Give the player the game, with the same context they would get from the listing. Watch without coaching through the first success or first quit. Record what they see and do, time to first controllable state and action, missed or accidental inputs, and where they stall. Ask what they were trying, why they think a failure happened, and what they would do next. Ask after the relevant action so the question does not teach the answer.
3. Exercise first load, first attempt, completion or failure, retry, focus loss, resize or orientation, audio, and progress across reload. Use the smallest supported viewport and actual device inputs. Capture a trace of the busiest scene when timing is in question. Mark emulated, local, hosted, and unverified runs explicitly.
4. Write one finding per cause worth testing. Include exact steps and two observations where available, with a proposed change and a test that would show whether it helped. For early qualitative sessions, report counts and observations to prioritize fixes. Use a representative quantitative comparison to estimate prevalence or lift.

## Count the right things

Use the host's native reports where suitable. Add only permitted, necessary events, omitting personal identifiers unless genuinely required and authorized. Keep project definitions separate from provider metrics and track one relevant guardrail for each experiment.

| Question | Example measurement | Compare alongside it |
| --- | --- | --- |
| Does the cover reach the intended player? | Clicks per eligible impression. | Downstream conversion on comparable traffic and placements. |
| Can a cold visitor begin? | Load success per attempt and elapsed time from launch to first controllable state on usable loads. | Failures and quits before control, by device and network. |
| Do players learn the game? | First meaningful action and first success each divided by sessions that reached control. | Early exits, mistaken inputs, and observation notes. |
| Does challenge encourage another attempt? | Retries per eligible failure, with elapsed time from failure to the next controllable attempt. | Quit point, progression, and completion by stage. |
| Do players return? | Return rate for explicitly defined new-player cohorts and return windows. | Sample size, save recovery, device mix, and reasons for return. |
| Does monetization preserve sessions? | Post-break continuation per eligible break and developer ad revenue per 1,000 plays. | Ad no-fill/error rate, ad frequency, playtime, and return rate. |

Report numerators, denominators, cohort maturity, build, window, and filters. For sparse samples, show individual times or a range alongside counts. Define the minimum improvement that would justify the change, and set experiment duration or sample size before starting. If assignment is randomized, keep it consistent across repeat plays, check the split, and report uncertainty and the guardrail. Compare sequential builds descriptively where traffic, placements, or dates differ. [Kohavi et al., controlled web experiments](https://ai.stanford.edu/~ronnyk/GuideControlledExperiments.pdf)

Use the [playtest CSV and `summarize` tool](tools.md#playtest-csv) to compute counts and medians from manual observations or an engine's test output. Capture a trial for each agreed scenario, variant, and set of test conditions. Keep human participant observations, scripted checks, and modeled results in separate cohorts.

## Example diagnosis

Suppose a 2D platformer attracts clicks and loads successfully, but a large share of sessions ends at the first moving platform. Observe a cold touch session and a cold keyboard session. If touch players see the landing too late because the camera follows behind and their thumb covers the right edge, try one change to camera framing or control placement. Compare progress past that obstacle on the same input type and check that accidental actions elsewhere did not increase. If the issue occurs only during frame drops, profile that scene before changing level geometry. If a rewarded continue is proposed, first test a complete normal retry path and check that losing this early never depends on a reward.

## Compact decision record

| Field | Record |
| --- | --- |
| Decision | Player and action under review, build, device, and release stage. |
| Evidence | One observed finding or a clearly stated hypothesis, counts or reproduction steps, and source for any platform rule. |
| Change | Smallest candidate fix or test, and who or what it affects. |
| Decision rule | Observable pass condition or one primary metric and guardrail, including denominators. |
| Result | Observed outcome, uncertainty, and relevant coverage still unverified. |
