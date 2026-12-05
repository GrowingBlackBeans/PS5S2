# Brief: the speed domain (v1, 4 Dec 2026; for Claude and Fable B, run separately)

Read `EVALUATION/briefs/COMMON-v1.md` first. Its material, method, deliverables and hard rules all apply. Your folder
is `EVALUATION/cycles/<cycle>/<you>/speed/`.

**The question.** From the snapshot: where does a frame's time go, and what limits the frame rate? Consider the
game's own CPU work (job 1, seam A), the front and the back (job 2), the PS5's GPU, the waits between them (seams B
and C), and loads. Answer per era, per place, and per regime.

**Also say:**
- how much of the GPU's time is the emulator's own work (uploads, decodes, copies, extra passes) and how much is the
  game's rendering, as far as the corpus can tell;
- whether the answer differs between the eras, and between the field walk, after the black, and other places;
- which seam-map rows the answer rests on, and which rows are thin.

**Numbers:** the seam map's speed rows. Fps from a run with a costly instrument on is not the game's speed: keep those
runs apart.
