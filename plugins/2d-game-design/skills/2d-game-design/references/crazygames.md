# CrazyGames launch guide

Official documentation checked December 5, 2026. Refresh the linked requirements for the target build and stage before making a submission decision. Use the actual Developer Portal status for that game.

## Basic Launch

Basic Launch is limited-audience evaluation after initial QA. The SDK is optional and platform monetization is disabled, including for builds that integrate it. Remove external ads. The standard evaluation window closes after at least seven days and 500 plays, or at 21 days if the play count is still below 500. Strong results can lead to Full Launch selection. A small set of invited or multiplayer games can take a different path. [CrazyGames launch process](https://docs.crazygames.com/), [requirements overview](https://docs.crazygames.com/requirements/intro/), [Basic Launch guide](https://docs.crazygames.com/resources/basic-launch-metrics/)

### Submission checks

Use [the local web tools](tools.md#browser-export-checks) to inventory the final export with the applicable budget and exercise locally served builds in a resizable iframe. Verify initial loading and portal behavior with a browser trace and the applicable Developer Portal preview.

1. **Measure the actual upload.** General limits are 250 MB total, 1,500 files, and 50 MB initial download. With the optional SDK, measure initial loading through the first `gameplayStart` on entry to a genuinely playable state. For an SDK-free bundle the total size is used, so its cap is 50 MB. Mobile homepage eligibility calls for at most 20 MB initial download, or 20 MB total for an SDK-free build. The technical page also specifies a separate time-to-gameplay check for externally loaded files. Use relative package paths and recheck the current size rules. [Technical requirements](https://docs.crazygames.com/requirements/technical/)
2. **Play in an embed.** Use Chrome and Edge, a 16:9 iframe at representative platform sizes including 821 × 462, and device pixel ratio 1. Verify asset loading, focus, text, controls, consistent physics across refresh rates, and English localization. Test Safari and lower-end Chromebook hardware for their intended coverage. For a mobile claim, verify physical touch, orientation, safe areas, and interrupted audio on the relevant devices. Let CrazyGames supply fullscreen. [Technical requirements](https://docs.crazygames.com/requirements/technical/), [gameplay requirements](https://docs.crazygames.com/requirements/gameplay/)
3. **Check the first attempt and restart.** Use a fresh profile from load through first meaningful action, failure or completion, and retry; then reload the same profile to test intended saves. Keep external login out of the build and review the platform's age, originality, and cross-promotion requirements, including the specific link exceptions. Prove continued play with no monetization or available SDK services. [Gameplay requirements](https://docs.crazygames.com/requirements/gameplay/), [account integration](https://docs.crazygames.com/requirements/account-integration/), [advertisement requirements](https://docs.crazygames.com/requirements/ads/)
4. **Check the promise players click.** Supply the description and controls, three covers (1920 × 1080 landscape, 800 × 1200 portrait, 800 × 800 square), and landscape and portrait previews following current specs. Check each crop at thumbnail size. Make the distinctive action recognizable and show actual representative play in the preview. Record local QA and Developer Portal preview separately. [Requirements overview](https://docs.crazygames.com/requirements/intro/), [game covers](https://docs.crazygames.com/requirements/game-covers/), [Developer Portal preview FAQ](https://docs.crazygames.com/faq/)

### Interpret the evaluation

Games starting or restarting Basic Launch on or after November 23, 2026 use all four metrics below. Earlier starts use the previous scoring even when the window is extended. Read engagement by build, date, eligible cohort, device, and placement when available. The platform's illustrative metrics for successful games are guidance. Keep them distinct from published eligibility rules and project test targets. [Basic Launch guide](https://docs.crazygames.com/resources/basic-launch-metrics/)

| Platform metric | Definition and first diagnostic |
| --- | --- |
| Click-through rate | Thumbnail clicks divided by visible impressions. Check clarity at actual size and compare within placement or category when possible. |
| Gameplay conversion | Share of game-page visits reaching at least one minute of play. Inspect loading, first controllable state, and early drop-off separately. |
| Average playtime | Average time per play. Use level and retry observations to explain short or long plays. The dashboard can include idle time while the game is foregrounded. |
| Day 1 retention | Share of new players who return to play exactly one day after first play. Use matured cohorts and check save and replay value before assuming a content shortage. |

Use the portal's definitions when reporting its metrics. Track first action locally where permitted. An iframe loaded event can precede a playable game, and a click or a `gameplayStart` event does not meet the portal's one-minute conversion definition. For a cover experiment, monitor downstream conversion as well as clicks. [Data dictionary](https://docs.crazygames.com/resources/data-dictionary/), [cover experiments](https://docs.crazygames.com/resources/artwork-experiments/)

## Full Launch

Full Launch adds SDK integration and full QA. Deliver gameplay immediately for new players, with one click maximum if immediate entry is infeasible. Use the proper SDK version for the engine, honor the platform's `muteAudio` setting, and signal real `gameplayStart` and `gameplayStop` transitions. Add the applicable account, multiplayer, and cloud progress mechanisms, and test guest access and recovery against the chosen save method. In-game purchases are an invitation-only program and have their own implementation rules. [Requirements overview](https://docs.crazygames.com/requirements/intro/), [gameplay requirements](https://docs.crazygames.com/requirements/gameplay/), [SDK game module](https://docs.crazygames.com/sdk/game/), [account integration](https://docs.crazygames.com/requirements/account-integration/)

### Ad behavior and tests

Use the CrazyGames SDK for ad requests. Put a midgame opportunity at a natural results or stage boundary. Keep rewarded offers optional and understandable. Give continuing without an ad equal visual prominence and provide an alternative to viewing an ad, such as earning the reward through play. Follow the platform rules for offer frequency, banners, and scheduling. Preserve a functional game with ad blocking, and hide or disable offers that cannot work. [Advertisement requirements](https://docs.crazygames.com/requirements/ads/)

| Scenario | Expected result |
| --- | --- |
| Midgame opportunity | During the request, stop gameplay progression and prevent another activation. Mute game audio when the ad actually starts. After finish or error, reapply effective mute settings and continue to the intended destination once. |
| Rewarded ad completed | Offer named the benefit and the ad before opt-in. Confirmed completion grants exactly one reward and acknowledges it. Duplicate or stale callbacks leave the reward unchanged. |
| Decline, disabled, no fill, cooldown, ad blocker, or error | Continue remains usable, with no reward granted through the ad path. Preserve normal progress and avoid a second ad at the same transition. |
| Background, resume, or an interrupted request | Confirm the game stays safe while the overlay is active. Exercise the engine's documented finish and error paths so timers, audio, focus, and input return to the right state. |

Verify hook order and save behavior first in the documented SDK test environment, then in the authorized portal preview when available. Keep simulation outcomes separate from observed live fill, payout, and approval. [SDK introduction](https://docs.crazygames.com/sdk/intro/), [video ad API and callbacks](https://docs.crazygames.com/sdk/video-ads/)
