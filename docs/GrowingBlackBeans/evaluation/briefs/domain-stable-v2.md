# Brief: the stable domain (v2, 4 Dec 2026, after cycle 1; for Claude and Fable B, run separately)

Read `EVALUATION/briefs/COMMON-v2.md` first. Its material, method, deliverables and hard rules all apply. Your folder
is `EVALUATION/cycles/<cycle>/<you>/stable/`.

**The question.** From the snapshot: does the game keep running, and does memory hold out? Answer per era and per
place.
- How often do runs crash or fail to finish? Where, and on which thread?
- How close does the pool come to the wall: the largest free block, time under 16 MiB, refusals, OOM events?
- Do loads (the black) differ in length and in what they do to memory?
- Which of these come together? For example, do crashes follow a small largest block?

**Numbers:** the seam map's stable rows. Use the driver column for the largest free block (`_min_mib` mixes two
sources). Where a runner record exists (`result.json`, `runner-result.json`), it outranks the scorer's survival: the
scorer can't see the runner's own refusals. Crash reports can be read for the thread and reason; Vampinity's
`tools/Vampinity/anatomy/crash_census.py` in the GHB clone classifies them.

**New in v2 (from cycle 1's sealed read and comparison):**
- **How long a session lasts before it fails** (cycle 1's biggest unknown): hand-played and long sessions, their
  endings, and their time at the wall.
- Is what's left at the wall broken up or used up (the largest block against the total free)?
- Crash kinds against refusals, by build, docked against handheld.
- Use `stk/runner_record.py` for every start that has a runner record.
