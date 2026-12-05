# The town-fade flash

*5 Dec 2026. Numbers are from the test logs, the kit READ files and the
staged runs; nothing here is a new claim, and there is no judgement on play settings or on any rollback — those are the
project owner's calls.*

On the walk into the town, some starts show a broken picture for a fraction of a second, right as the town
loads or at the gate. It clears on its own and play continues.

## What it looks like

Four kinds have been seen (one frame of each is attached):

- **Pale wash** — the picture washes out bright for a moment at the town fade. `mx-t1-transition-wash-185.png`
- **Black frame with scattered bits** — mostly black with small fragments, just after the fade.
  `mx-t2-junk-blackpatches-196.png`
- **Coloured blocks** — blocky colour noise in the town. `mx-t3-cleanfade-intown-blocknoise.png`
- **Black with scattered bits + wash together** — the strongest one seen.
  `c-t5-CONTROL-junk-blackpatches-wash-187-190.png`
- A **tiled-garbage** variant (fragments of houses/sky repeated across a mostly-black frame) appeared once on a fresh
  boot; see the sitting-2 grid `sitting2-ws2-junk-209.25-209.60.png`.
- A separate **black-with-only-Navi's-light** dropout also occurs mid-fade (run2565).

## Counts by build and condition

Builds: **T191bsq** (the older build) and **T191bsqW** (the newer build; "v4.0d" is T191bsqW with three extra
fixes on — the settings the owner plays). Walks: **short** = the gate walk, **long** = the shop walk.

- **T191bsq — 0 of 11.** No flash in any run: 3 early-in-a-session (run2549, 2550, 2551) + 8 on a fresh boot
  (run2568, 2569, 2572, 2573, 2576, 2577, 2580, 2581).
- **T191bsqW, fresh boot — 1 of 8.** Only run2582 flashed (tiled garbage, long walk); the other seven were clean
  (run2570, 2571, 2574, 2575, 2578, 2579, 2583). The one flash was the 15th game start on that boot, so "fresh" here
  means few starts, not zero uptime.
- **T191bsqW, after a long session, short walk — 4 of 9, plus 1 flagged.** Made up of 3 of 6 on the test settings
  (run2559, 2560, 2561 flashed; run2557 flagged, see below; run2558, 2562 clean) and 1 of 3 on the owner's live settings (below).
- **T191bsqW, after a long session, long walk — 0 of 2** (run2555, 2556).
- **MAX_RESOLUTION split (long session, short walk):** off = 2 of 3 flashed (run2559, 2561), plus run2557 flagged: on a second look (5 Dec) its one pale grey frame
  as the picture returns is not clearly garbage, so it is not counted; on = 1 of 3
  (run2560 flashed; run2558, 2562 clean).
- **Live settings (v4.0d) — 1 of 3** (run2565 flashed; run2566, 2567 clean).

(A separate newer build, T221p, flashed 2 of 3 that afternoon — run2552, 2554 flashed, run2553 clean.)

So far T191bsq has not flashed in 11 starts; T191bsqW (and T221p) have, much more often after a long session, but at
least once early in a session too. Eleven starts is not yet proof that T191bsq is free of it. Refused graphics requests have come alongside it (for example 5 on run2582).

## Ruled out

- **MAX_RESOLUTION is not the cause.** The flash appeared with it off and with it on (see the split above), and picture
  sharpness looked the same by eye either way.
- **The "free graphics memory below ~11 MiB" idea is withdrawn.** It came from a mis-aligned measurement window. In a
  fixed window at the load, the flashing starts had 12-48 MiB free and the clean starts 10-90 MiB — the ranges overlap
  (the lowest, 10 MiB, was clean), so free memory at the load does not separate flash from clean. See the scatter below.

## Open

- **Both builds on an aged console, head to head** — a long-running comparison is planned to see whether the newer
  build is actually worse than the older one within a long session.
- **The texture-sharing switch (TEX_SHARE)** — a small off/on screening is being read; results to be added here.

## How the flash is counted

- **junk_detect** scans each recording for scene-change spikes at the town load/fade, gated by brightness, and confirms
  an event only when a disruption and a return are paired within a short span.
- It **misses the black-with-only-Navi dropout** (it reads the return as a normal picture), so that kind is caught by a
  by-eye pass; the kit's reader now also flags black dropouts automatically.
- The **pale-wash and coloured-block** kinds are confirmed by eye. Every count above was checked frame by frame, so the
  automated counts are a floor.

## Pictures

| | |
|---|---|
| Pale wash (run2557, flagged, not counted) | ![](img/mx-t1-transition-wash-185.png) |
| Black with scattered bits (run2559) | ![](img/mx-t2-junk-blackpatches-196.png) |
| Coloured blocks in town (run2561) | ![](img/mx-t3-cleanfade-intown-blocknoise.png) |
| Black bits + wash (run2560) | ![](img/c-t5-CONTROL-junk-blackpatches-wash-187-190.png) |
| Tiled garbage, fresh boot (run2582, 209.25-209.60 s) | ![](img/sitting2-ws2-junk-209.25-209.60.png) |

Free graphics memory at the load against boot age (app PID): no line separates flash from clean.

![](img/census-scatter.png)

See also [town-fade-junk-in-controls.md](town-fade-junk-in-controls.md) (5 Dec): the same junk in control starts.
