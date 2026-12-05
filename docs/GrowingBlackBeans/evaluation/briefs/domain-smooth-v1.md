# Brief: the smooth domain (v1, 4 Dec 2026; for Claude and Fable B, run separately)

Read `EVALUATION/briefs/COMMON-v1.md` first. Its material, method, deliverables and hard rules all apply. Your folder
is `EVALUATION/cycles/<cycle>/<you>/smooth/`.

**The question.** From the snapshot: how evenly do frames arrive, and where and why do they stall? A hitch is a frame
far longer than its neighbours: a stutter the player feels. Answer per era and per place.
- Where are the hitches: walking, at a load, after a load, at a place?
- What coincides with them: shader builds, the graphics side falling behind (present wait), loads, memory pressure,
  or nothing logged ("unattributed")?
- How often, and how long?

**Numbers:** the seam map's smooth rows: the 1% low and worst frame per window, the hitch window share (windows whose
worst frame is 100 ms or more), and the worst frame after the black. Two scorer columns (`hitch_ms_per_min`,
`game_speed`) are empty in this snapshot, and flashes have 4 runs: say what can't be measured rather than stretch.
eglog's `Run.hitches()` names a likely cause per window; say how far that rule can be trusted.
