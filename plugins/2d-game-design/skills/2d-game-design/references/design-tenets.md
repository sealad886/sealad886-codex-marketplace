# Design tenets for 2D games

Use these as starting hypotheses about what a player can perceive, control, and learn. Choose the tests that fit the intended experience. A targeted review of primary studies, a developer account, and platform documentation informed these tenets. The observations and pass conditions below are proposed design tests.

## 1. Give the repeating action a consequence worth considering

Write one cycle in player terms. A goal creates a choice, the action changes the game state, and the player uses the result to make the next choice. An arcade player might decide whether to risk a shorter route. A puzzle player might orient one piece to help now or leave space for the next piece. A narrative game can renew interest through discovery or consequences without adding an upgrade economy.

**Test.** Play a single complete encounter without unlocks. Ask the player what they were deciding, what tradeoff they noticed, and what they would try on a second attempt. If they can repeat the action without attending to its outcome, test a more consequential choice or remove an unnecessary step. This is a design heuristic. In two Flash games, the tested optional rewards reduced playtime, showing that extra incentives can compete with the experience they are meant to support. [Andersen et al., CHI 2011](https://grail.cs.washington.edu/projects/game-abtesting/chi2011/chi2011.pdf)

## 2. Get the player to meaningful control early

Put the first decision in a forgiving scene with a visible goal and one useful input. Teach a move when it becomes useful, let the player try it safely, and offer deeper help where necessary. A game with an unfamiliar rule can benefit from more guidance than one whose controls and goal are familiar.

**Test.** Hand a cold build to new players, leave them uncoached, and record when each player acts, succeeds, or gets stuck. Try a contextual hint if the same confusion recurs. A field study with more than 45,000 players found improvements in the most complex game and little engagement benefit from tutorials in two simpler games. The games and audiences differed, so test the tutorial on this game. [Andersen et al., CHI 2012](https://grail.cs.washington.edu/wp-content/uploads/2015/08/andersen2012tio.pdf)

## 3. Make controls reliably express intent

Tune input, motion, collision, and the camera together. Give touch targets room and maintain control visibility while fingers cover the screen. A precision platformer can test short jump buffering or coyote time around landing and ledge boundaries. A turn-based puzzle may benefit more from a reliable undo and obvious selection state.

**Test.** Repeat early, on-time, and late inputs at the same obstacle with each supported input. Check accidental actions, stuck keys after focus loss, and whether a player can explain what input the game accepted. Tune the forgiveness window against the intended challenge. The creator of Celeste documents several techniques used in that platformer. This is practitioner evidence for candidate techniques. [Maddy Thorson, Celeste & Forgiveness](https://www.maddymakesgames.com/articles/celeste_and_forgiveness/)

## 4. Make action and outcome easy to connect

Show distinct cues for accepted input, success, and failure. A moving hazard should remain trackable during a hit effect, and an invalid move should indicate what blocked it. Preserve the meaning of essential cues with sound muted and effects reduced.

**Test.** Ask players to name the cause of a result with standard and simplified feedback. Compare recognition and missed cues before increasing effect intensity. A preregistered experiment in one action RPG linked success-dependent feedback to stronger measured motives. The tested amplification reduced those motives and may have changed perceived agency. An earlier experiment found longer play with certain animations in two different casual games. Their manipulations and outcomes differed. [Kao et al., CHI 2024](https://people.csail.mit.edu/dkao/pdf/3613904.3642656.pdf), [Andersen et al., CHI 2011](https://grail.cs.washington.edu/projects/game-abtesting/chi2011/chi2011.pdf)

## 5. Keep critical information readable during play

Separate actors, hazards, destinations, and interactable objects from scenery. Use shape, outline, texture, text, or another cue with color. Check HUD legibility against the busiest backgrounds. Give the player a way to perceive essential instructions and state with their available inputs and sensory channels. Set camera look-ahead and zoom so consequential hazards enter view with enough time for the intended response.

**Test.** Use the smallest supported screen and typical embedded sizes. Check contrast against several backgrounds, play muted and with effects reduced, and ask players to find hazards and controls at actual play speed. Include players with relevant access needs when available. Xbox accessibility guidance addresses contrast and redundant cues. CrazyGames requires readable content in responsive embeds and at device pixel ratio 1. [Xbox contrast guidance](https://docs.xbox.com/build/game-principles/accessibility/xag-deep-dives/xag-102-contrast), [Xbox additional cues](https://docs.xbox.com/build/game-principles/accessibility/xag-deep-dives/xag-103-additional-cues), [CrazyGames gameplay requirements](https://docs.crazygames.com/requirements/gameplay/)

## 6. Make challenge teach and progression change play

Introduce a rule in isolation, vary it, then combine it with a known rule when players can recognize both. Make failure explainable and let the player retry near the decision that matters. For a campaign, decide which skills carry forward, what new situations make those skills interesting, and what progress persists when the player leaves.

**Test.** After a failure, ask what happened and what the player will try differently. Compare repeated failures, restart time, and quit points by challenge and player experience. Verify that returning players can resume at a sensible point. A small single-player prototype study found that how players interpreted failure shaped their perception of difficulty. Use that as a reason to observe attribution in this game. [Juul, Fear of Failing?](https://www.jesperjuul.net/text/fearoffailing/)

## 7. Treat performance as part of the controls

Budget cold startup to the first controllable state, and measure frame pacing in the busiest real scene. Match simulation and input timing across frame rates. Design pause, focus loss, and resume so the player can reconnect with the game without lost input, unfair elapsed time, or broken audio.

**Test.** Compare a recorded input sequence at two supported refresh rates where timing matters. Profile repeated cold loads, input response, slow frames, and memory pressure on representative hardware. Test a throttled browser when a physical device is unavailable and record the coverage gap. Chrome documents measurement tools. CrazyGames publishes its own consistency and compatibility requirements. [Chrome DevTools runtime performance](https://developer.chrome.com/docs/devtools/performance), [CrazyGames technical requirements](https://docs.crazygames.com/requirements/technical/), [CrazyGames gameplay requirements](https://docs.crazygames.com/requirements/gameplay/)

## 8. Preserve the core loop through monetization

Give players a complete intended session without ads. For an eligible ad-funded build, place interstitials at natural breaks and show a clearly optional reward with an obvious alternative. A store purchase should describe the value the player receives. Choose a model the game can sustain without deliberately making controls, difficulty, or progression worse.

**Test.** Complete a session with ads unavailable, then exercise decline, success, failure, and duplicate completion. Confirm play, audio, and progress recover as designed and a confirmed reward arrives once. Compare post-break continuation and return behavior with developer revenue. CrazyGames and Poki establish placement and lifecycle guidance. The game's own data is needed to estimate revenue and retention effects. [CrazyGames ad requirements](https://docs.crazygames.com/requirements/ads/), [Poki monetization](https://developers.poki.com/guide/how-monetization-works)

## 9. Let observations change the design

Trace the audience from the cover or store promise through loading, first action, first success, retries, and return. Write down the likely cause of a drop-off and what observation would overturn it. Use playtests to identify causes worth testing and comparable, randomized traffic where feasible to measure effects.

**Test.** Hold the rest of the build steady. Before running an experiment, agree on the main metric, an experience guardrail, the eligible population, and the decision to make. Report the result with counts, uncertainty, and device or audience differences. Choose thresholds for the project and metric. [Kohavi et al., controlled web experiments](https://ai.stanford.edu/~ronnyk/GuideControlledExperiments.pdf), [CrazyGames data dictionary](https://docs.crazygames.com/resources/data-dictionary/)
