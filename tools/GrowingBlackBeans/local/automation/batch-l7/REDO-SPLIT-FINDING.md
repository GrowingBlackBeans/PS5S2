# L7 redo (auto-20261127-001615): two states in one batch — what the logs show (27 Nov, desk)

## The split
- Starts 1-14 (00:17-02:14): field ~80-94k ring words a frame, host GPU ~10-12 ms, 25-29 fps; the area past the
  field is light too. 7 of the 14 missed the field gate (`wait_timeout line=92`, the same picture each time).
- Starts 15-22 (02:25-03:46): ~170k words, ~38 ms, ~15 fps, no misses — the same as **all 87 earlier runner starts**
  (batches B, C, L7 sittings 1-2, the 26 Nov rerun: 0 fast).
- The flip came between starts 14 and 15, during a cache restore, with nobody at the console.
- The title and menus are the same in both (0.9-4.7k words, ~57-60 fps). The split begins at the first field window.
- The GPU time per ring word differs too (0.12 vs 0.22 ms/k): the slow state isn't just more draws, each one costs
  more on the GPU (more pixels or extra passes). The back thread's cost per word is about the same (0.20 vs 0.22).
- Gate misses follow from the speed: the steered leg takes ~41 s fast against 46-75 s slow (the game moves per
  frame), so the open-loop pushes after line 75 carry Link about twice as far.

## Ruled out (same in every start of both groups)
- env: every `EDEN_ENV` line the process took (heap.log), the arm lines apart; booted `script=auto-run-*`.
- build 01.219.028; boot trace and stderr boot lines (no diff apart from timestamps); launch: Handheld, 1x, 1080p 60 Hz.
- caches: whole-cache restore, checked, every start; boot 80770 / 0 left / 3 own / count 4.
- save: `EDEN_TEST_DISCARD_SAVE` copies the real save afresh every start (savedata_factory.cpp); same FS calls.
- clock of day: 25 Nov 00:05-00:28 was slow, 27 Nov 00:17-02:14 fast.
- the runner patch: only adds the `env_not_taken` stop; launching is unchanged.
- dropped mesh draws (32 a start in all 22, the print is capped) and pipeline refusals: no separation.

## What was new tonight
- The fresh console reboot before the batch (`--new-boot`), the first under the new rule. The fast state lasted
  ~2 h 10 min from it, then never came back.

## Not known
- What the game drew differently. Nothing in the logs shows the picture: one capture of a fast start settles it.
