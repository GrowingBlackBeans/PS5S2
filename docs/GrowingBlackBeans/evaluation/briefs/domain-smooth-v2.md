# Brief: the smooth domain (v2, 4 Dec 2026, after cycle 1; for Claude and Fable B, run separately)

Read `EVALUATION/briefs/COMMON-v2.md` first. Its material, method, deliverables and hard rules all apply. Your folder
is `EVALUATION/cycles/<cycle>/<you>/smooth/`.

**The question.** From the snapshot: how evenly do frames arrive, and where and why do they stall? A hitch is a frame
far longer than its neighbours: a stutter the player feels. Answer per era and per place.
- Where are the hitches: walking, at a load, after a load, at a place?
- What coincides with them: shader builds, the graphics side falling behind (present wait), loads, memory pressure,
  or nothing logged ("unattributed")?
- How often, and how long?

**Numbers:** the seam map's smooth rows: the 1% low and worst frame per window, the hitch window share (the windows
eglog's `Run.hitches()` names), and the worst frame after the black. Two scorer columns (`hitch_ms_per_min`,
`game_speed`) are empty in this snapshot, and flashes have 4 runs: say what can't be measured rather than stretch.
eglog's `Run.hitches()` names a likely cause per window; say how far that rule can be trusted.

**New in v2 (from cycle 1's sealed read and comparison):**
- `Run.hitches()` changed after cycle 1 (#66): a frame ≥ 100 ms and ≥ 2× the window's mean without that frame; stall windows (a frame of 500 ms or more, 20+ frames) reported as "stall or short load"; "GPU thread behind" when the wait is ≥ 100 ms, or ≥ 20 ms and 1.5× the usual wait nearby (the play windows within 60 s). Cycle 1's numbers used the old rule (worst frame ≥ 100 ms);
  say which rule each number uses.
- Does a shader build after the load cost more than one on the walk?
- Does the 1% low sit one screen refresh above the mean frame?
- The walk's stutter by firmware, console and cache (12.40 against 13.60 against 9.40).
- Game speed from `eglog/probes.py` where its lines exist.
