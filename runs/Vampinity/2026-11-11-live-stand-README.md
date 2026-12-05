# Heavy-view standing kits, 11 Nov 2026: build gate, per-draw live switches and the draw census on T122, T126 and T127 (runs 1111 to 1179)

Three kits that stood the player still at one heavy view in the first area (the view with the most draws per frame, where the back GPU thread sets the pace), docked at 1x: the heavy-view gate comparing T122 and T126 (five pairs of starts, T122 / T126 / T122 back to back), six live-switch starts on T126 that flipped one per-draw switch between two arms, and the draw census on T127 (one standing start and one walking-loop start). 18 run folders (runs 1111 to 1112, 1121 to 1122, 1137 to 1142, 1147 to 1148, 1166 to 1169, 1178 to 1179); 17 counted. Each folder holds the logs as they came off
the console, redacted line by line, with its own `NOTE.md` and `declared.json`.

## Setup

- **Console:** base PS5, resolution 1x, docked (each folder's `declared.json` says which).
  Writes go to a copy (`EDEN_TEST_DISCARD_SAVE=1`) where the kit set it, never to the owner's save.
- **Builds** are named by the binary each run booted: the boot trace's build date, and the store line's build number (= the eboot's size in bytes) where the log has one. A name like `T128/T129` means one binary that carried both kit names; `untagged (...)` is a binary no note names. Where a kit ran on a later binary than its plan named, the table shows the binary it booted.
- **Env:** `env.txt` in each folder is the full list; `declared.json` lists the run's lines that differ from its kit's
  first control in this set (`arm_lines`). Each folder has its own `NOTE.md`.
- **Logs** are as they came off the console, redacted line by line (the console user number, the save-profile id,
  other titles in config.json, private words); timestamps and numbers are unchanged. Folders hold the files the run
  left: older runs have no `config.json`, and a start that never ran has only its report and result.
- **Counted** = "no" only where the run never reached gameplay or the kit's own read or rule says it is not counted
  or not readable; the reason is in the table and in NOTE.md.
- **"Clean"** is the ending class (script end or time limit, no crash or hang), not a picture judgment.
- **`store_at_boot`** in NOTE.md and `declared.json` is the first store line of the start (older builds print none).
- **Route:** a steered walk (13 steering points, steered by the minimap) to the heavy view, then standing still for six 20 s live phases (twelve for the switch starts). The walk stops at slightly different camera angles each start, which turned out to matter. The census walk start used a loop route instead.
- **Kit heavy-stand:** pairs of starts (s1 and s2) with both live arms identical: T122 (run 1111, 1112), T126 (1121, 1122), then a back-to-back sequence T122 (1166, 1167), T126 (1168, 1169), T122 (1178, 1179).
- **Kit live-heavy:** six single starts on T126 with a live A/B (ABBA order, 12 phases) flipping one switch: DMA miss wait (1137), UBO share (1138), UBO bind trim (1139), a profile start with the whole fast-draw chain on and nothing flipped (1140), the first chain switch (1141), the draw switch (1142). The last two had the fast-draw stack on at boot.
- **Kit census:** the draw census on T127, on from boot in both arms (no census-off phase), standing at the heavy view (1147) and one walking loop of three laps of 25 steering points (1148).
- **Window:** each live phase is 20 s with the first 2 s not counted; fps is frames divided by seconds over the counted phases. Frames were checked by eye in every start.
- **Mode:** docked, 1x; the per-draw switch starts used one save.
- **Builds in this batch:** T122, T126, T127.

## The runs

"How it ended" is the runner's ending and the app seconds (`result.json`). "Result" is the short form of each
folder's `NOTE.md` result line.

| run | kit | arm | build | console | route | how it ended | result | counted |
|---|---|---|---|---|---|---|---|---|
| 1111 | heavy-stand | S1 (first start of the first T122 pair; both live arms identical) | T122 | docked | heavy-view stand | script end (267 s) | clean, 17.91 fps | yes |
| 1112 | heavy-stand | S2 (second start of the first T122 pair; both live arms identical) | T122 | docked | heavy-view stand | script end (257 s) | clean, 17.46 fps | yes |
| 1121 | heavy-stand | S1 (first start of the T126 pair; both live arms identical) | T126 | docked | heavy-view stand | script end (270 s) | clean, cold first phase | yes |
| 1122 | heavy-stand | S2 (second start of the T126 pair; both live arms identical) | T126 | docked | heavy-view stand | script end (262 s) | clean, 17.14 fps | yes |
| 1137 | live-heavy | A/B live: DMA miss wait off / on (ABBA, 12 phases) | T126 | docked | heavy-view stand | script end (381 s) | clean, DMA wait +0.09 | yes |
| 1138 | live-heavy | A/B live: UBO share off / on (ABBA, 12 phases) | T126 | docked | heavy-view stand | script end (375 s) | clean, UBO share -0.05 | yes |
| 1139 | live-heavy | A/B live: UBO bind trim off / on (ABBA, 12 phases) | T126 | docked | heavy-view stand | script end (382 s) | clean, trim +0.10 | yes |
| 1140 | live-heavy | A/A live with the profiler and the whole fast-draw chain on at boot | T126 | docked | heavy-view stand | script end (284 s) | profile, nearby view | no: route missed before the measure: the steering overshot and the player stood at a neighbouring view, not the heavy one; kept only as a profile of that view |
| 1141 | live-heavy | A/B live: first chain switch off / on (fast-draw stack on at boot) | T126 | docked | heavy-view stand | script end (393 s) | clean, chain -0.03 | yes |
| 1142 | live-heavy | A/B live: draw switch off / on (fast-draw stack and first chain switch on at boot) | T126 | docked | heavy-view stand | script end (381 s) | clean, draw +0.05 | yes |
| 1147 | census | A/A live with the draw census on (T127, no census-off phase) | T127 | docked | heavy-view stand | script end (270 s) | clean, census | yes |
| 1148 | census | walking loop with the draw census on (T127) | T127 | docked | walking loop | script end (212 s) | clean, census walk | yes |
| 1166 | heavy-stand | S1 (T122, first old leg of the back-to-back sequence; both live arms identical) | T122 | docked | heavy-view stand | script end (270 s) | clean, one dip phase | yes |
| 1167 | heavy-stand | S2 (T122, first old leg; both live arms identical) | T122 | docked | heavy-view stand | script end (260 s) | clean, 16.87 fps | yes |
| 1168 | heavy-stand | S1 (T126, middle leg of the back-to-back sequence; both live arms identical) | T126 | docked | heavy-view stand | script end (269 s) | clean, one dip phase | yes |
| 1169 | heavy-stand | S2 (T126, middle leg; both live arms identical) | T126 | docked | heavy-view stand | script end (260 s) | clean, 17.49 fps | yes |
| 1178 | heavy-stand | S1 (T122, second old leg, an hour after the T126 leg; both live arms identical) | T122 | docked | heavy-view stand | script end (274 s) | clean, 18.01 fps | yes |
| 1179 | heavy-stand | S2 (T122, second old leg; both live arms identical) | T122 | docked | heavy-view stand | script end (262 s) | clean, one dip phase | yes |

## What each kit tested, and what it showed

**Heavy-view gate (T122 / T126 / T122):** the question was whether T126, which adds nine switches (all off here), loses speed at the heavy view. Per-start means: T122 17.91 / 17.46 (first pair), T126 16.41 / 17.14 (the first start began cold, its first phase 15.29 and the other five about 16.6), then back to back: T122 17.74 / 16.87, T126 16.77 / 17.49, T122 18.01 / 17.51. Raw, T126 sat about 0.4 fps under the T122 starts around it, but T122's own starts span 1.14 fps and its mean rose by 0.46 fps between the first and last old leg. How much the view asks for (command words per frame) explains T122's own spread (r = 0.96): the steered walk stopped at a low close camera for some starts and a higher turned one for others, and T126 never landed in the low pose. Corrected for the view, T126 minus T122 is -0.13 fps back to back and -0.23 with all ten starts; the second read widened the honest range to about +0.3 to -0.5 fps (up to about 3%) with a best guess of -0.15 to -0.25, and found no pose-matched pair that came out positive. The back thread's time per command word moved +1.0% back to back (+1.8% over the day), inside T122's own range. T126's worst frames (113 to 131 ms) ran a little above T122's (79 to 109 ms). Verdict: no loss beyond the noise was shown, but 'costs nothing' is not shown either; a fixed-camera ABAB gate would settle it. The largest off cost found was one switch read on every register method (about 2 million a second), small and cheap to move.

**Per-draw live switches (T126):** each start flipped one switch and read the difference in clean phases (phases where the GPU briefly set the pace were left out). Same-state phases spread 0.05 to 0.27 fps and two identical arms differ by up to 0.08, so a switch needs about +0.1 fps with every pair the same sign. DMA miss wait +0.09 (every miss shows the shortened wait: 108.4 down to 106.1 microseconds, about 2%); UBO share -0.05 (5 of 6 pairs lower, only 5.5% of binds found a donor); UBO bind trim +0.10 (+0.05 without one low phase; about 5.5 tracker walks saved per draw, 4,017 to 4,026 draws a frame); first chain switch -0.03 (no counter of its own); draw switch +0.05 (no counter, but the front thread's wait per miss fell from 115.3 to 112.0 microseconds each time it turned on, so it did something). None beat the noise. The profile start (1140) overshot to a neighbouring view, so its numbers describe that view: 59% of draws took the chained fast path, and full draws were caused mainly by 'state changed' (35%) and 'handle data written' (34%); per draw the zoned back time was 9.58 microseconds against 8.68 in an earlier unchained profile, with buffer binding the largest block (3.06 of 9.58). Calls: DMA miss wait carry (low stakes, after a verify run), trim neutral, draw neutral (recheck with the profiler), chain switch retire as a separate switch, share retire.

**Draw census (T127):** standing at the heavy view, 3,678 to 3,752 draws a frame; only 0.1% repeat exactly from the frame before (about 4 draws), so replaying the last frame's draws is worth +0.0 fps. About 48% keep their pipeline, textures and targets from frame to frame (45% walking), but nearly all differ in the uniform buffer address, which the game points at a fresh place before each draw. Inside one frame the 3,690 draws use only about 736 distinct shapes: about 80% standing and about two thirds walking repeat a shape seen earlier in the same frame. That points at a frame-wide reuse of texture and descriptor work rather than a frame-to-frame replay; the second read lowered the honest ceiling to +1.1 to +2.1 fps at the heavy view, realistic +0.5 to +1, and less while walking. The standing start ran 17.53 fps (phases 17.45 to 17.60; the plan did not use it as a speed number); the walking loop 25.0 fps with draws a frame from 879 to 2,651. The census costs about 0.2 fps by its own clock (not measured on and off). One start per route, so the picture is thin.

## What it does not show

- A speed difference under about 0.3 fps between T122 and T126 at the heavy view: the steered walk ends at a different camera angle each start, and one pair of starts (T126 first) began cold.
- Draws per frame in the gate starts: no counter was on; command words per frame stand in for how much the view asks.
- Whether the two chain-type switches (and the draw switch) change the chained share: only the profile start has the counters, and it stood at a neighbouring view.
- Correctness of DMA miss wait, UBO share and UBO bind trim: no verify mode ran in any of these starts.
- The census cost on and off, a second heavy view, or a second walking route: one start per route.
- Why a few phases dipped about 1.1 to 1.3 fps with the back thread idle for a few seconds (both arms; not tied to a switch).

## Where the verdicts come from

The kits' reads and a second, sceptical read for each of the three kits (the heavy-view gate with the T126 pair, the per-draw switch tables, the census); where they differ the second read wins. The first T122 pair is also covered by the first T122 read. One run is no verdict; where a read survives, the words above are the kit's own, read against
a rule written before its starts.
