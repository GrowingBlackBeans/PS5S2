# Phase 6, batch IN: gbb5's instruments on the control, their cost and their first readings: the rules (DRAFT, 8 Dec 2026)

DRAFT: not frozen. It freezes on the user's OK after the proof start (below), before start 2 and before any other folder
is made. Kept beside the phase 4 rules because the batch kit reads them from here.

**What this is.** Piece 4 of the instrument plan (8 Dec): a186-gbb5 (`a186-gbb5/README.md`, 01.219.931) carries four
measure-only instruments and waveydude's flash counter, each off unless set. This batch turns each on alone against
gbb5's own controls:
- to check that turning it on doesn't move the seven numbers (its cost), as batch I1 did for the alpha's three;
- to collect the first readings for register rows S1, S5, F3 and F5 (and F1/M2's flash count on a warm store).

It also asks, from the same controls, whether gbb5 with nothing set behaves as the alpha does.

**It changes nothing in play.** No switch here is ever proposed for the play settings.

**When:** after phase 4's runs are done (the alpha stays installed through phase 4). gbb5 is installed once before the
proof start, and the alpha put back after the batch. Each install takes a reboot and ~2 h's wait. On the board: the
first console-free night after RF.

## The setting
- **Build:** a186-gbb5 (01.219.931) as built 8 Dec (eboot sha256 `3736d899a0bc5a9e…`), its store id forced to the
  alpha's.
- **Console:** base PS5, 13.60, the app's menu **handheld, 1x**.
- **Route and store:** the warm field route (c4fada64155f), the whole cache restored from ws2 before every start
  (`--warm-copy`).
- **Env:** the control env unchanged (byte-identical to L5's and 9C's controls). An arm adds one line (or two for m),
  as I1's arms did.

## Start 0: the proof start (before the rules freeze)
One gbb5 start with nothing added. It counts only if it boots exactly as the alpha does on ws2:
- `store prep_5093ab9e reused`, 80,770 known, 0 left to prepare;
- 3 own records, Total Pipeline Count 4;
- the driver's pipeline cache loaded.

The build log shows the forced id, and the id's own inputs hash to the alpha code's (`0f221957…`). But no forced-id
rebuild has yet been run on the console (runPlay8 on a186-gbb3 left no logs), and the driver's cache may be keyed on
the eboot.

**If the boot differs,** the batch doesn't start. The boot it gives is written into these rules as the batch's
required boot (as DG's seed copy was). Then the user decides between two options:
- go on, with the equivalence call below void;
- rebuild the driver cache for gbb5 first.

## The arms (each added to the control; 4 starts each)
| arm | line(s) added | prints (where) | what it settles |
|---|---|---|---|
| m | `EDEN_UP_MEM_MAP_EVERY_S=30`, `EDEN_UP_MEM_MAP_EVERY_MAX=16` | stderr: `EDEN_UP_MEM_MAP_EVERY <n>: vma …; separate pools … buffers …; heap …` every 30 s, and maps `mkw-vma-<pid>-9001nn.json` for the first 16 (to ~480 s) | **S1:** in warm controls, the buffer pool's slack and the heap's pinned pages from the walk through the load to 5 minutes after the black (`eglog/vmamap.py`) |
| u | `EDEN_UP_UPLOAD_BYTES=1` | stderr: `EDEN_UP_UPLOAD_BYTES window_ms=… bytes=…` every 5 s | **S5:** buffer upload bytes a second on the walk, at the load and after the black: the size of the double copy |
| t | `EDEN_UP_GPU_THREAD_CPU=1` | heap.log: `EDEN_UP_GPU_THREAD_CPU name=GPU\|GPUBack\|VulkanWorker cpu_ms=… wall_ms=…` every 5 s | **F3/F5:** each GPU thread's own CPU time, so busy against waiting is a clock, not an inference |
| s | `EDEN_SAMPLE_THREADS=GPUBack,GPU,VulkanWorker`, `EDEN_SAMPLE_START_S=100`, `EDEN_SAMPLE_COUNT=4000`, `EDEN_SAMPLE_ROUNDS=4` | `logs/sample-<pid>-<n>-<thread>.bin`: 12 windows of 20 s from 100 s, each thread in turn. Round 1 is the walk (100-160 s), round 2 the load (160-220), round 3 the rough minute after the black (220-280), round 4 after it (280-340) | **F3:** the back's steps inside `PrepareDraw` (`eglog/samples.py` with **gbb5's** ELF); **F5:** what VulkanWorker does |
| f | `EDEN_UP_FLASH_COUNT=1` | waveydude's counter's lines (1211) | **F1/M2's yardstick on a warm store:** its cost was tested on 20 Nov on gbb2, whose store was made fresh each start; never on ws2 |

**Not in it:**
- `EDEN_UP_VMA_SLACK_MAP`: m's clocked maps cover what it would show.
- Frame pointers: not in this build.
- **Any two instruments together:** each one's cost first.

**The sampler's timing** comes from L5's controls: the walk 92-165 s on the app clock, the black 151-162 s, the
after-black window 250-475 s. The sampler counts from the GPU threads' start, a few seconds after the app's. **If the
first s start shows a round outside its stretch,** START_S is corrected by an amendment before s's second start.

**Proof that an arm ran** (the kit's ADD and MARK):
- each arm's own line in each of its starts and in no other start:
  - m: `EDEN_UP_MEM_MAP_EVERY 1:`;
  - u: `EDEN_UP_UPLOAD_BYTES on:`;
  - t: `EDEN_UP_GPU_THREAD_CPU on:` (heap.log);
  - s: at least one `sample-*-GPUBack.bin`;
  - f: 1211's own start line;
- a start without its proof doesn't count.

## The order
30 starts: 10 controls and 4 of each arm. The first half is mirrored, so every arm and the controls share mean place
15.5:

`C m u t C s f C m u C t s f C C f s t C u m C f s C t u m C`

It starts and ends on a control, and never puts more than three arm starts in a row. About 6 h at 12 minutes a start:
one night. **If the night ends early,** stop between starts. 16-30 run the next night in the same order; the read
waits for all 30.

## What counts
As I1 and L5:
- a start, a control (a cut at the close counts: `CUT_CLOSE_OK`), and the state rule (FAST doesn't count and is rerun
  at the end);
- a whole-cache restore before every start;
- the boot of the proof start;
- a hang stops the runner, and the rest is planned from the next number.

**Minimums:**
- **Fewer than 7 eligible controls:** rerun controls first.
- **An arm with fewer than 4 counting starts:** its cost is "hold", and its readings are read from those that count.

## Numbers
The seven, as L5's: graphics refusals to script_end; the largest block at the black; seconds under 16 MiB; the worst
frame after the black; load length; field-walk fps; the after-black window worst. Survival is read apart.

## The calls
- **Cost, per arm:** the seven against this batch's eligible controls, two-sided permutation, moved at p < 0.01 (4
  against 10: the smallest p is 1/1,001). A crash in an arm when no control crashed is moved too.
  - **Moved:** that instrument's readings carry the move as a caveat, and it is never on where numbers are compared.
  - **Quiet:** "no cost seen" (4 against 10 is coarse).
- **Is gbb5 the alpha in practice** (reported, not a gate): the 10 gbb5 controls against the alpha's handheld controls
  of the nearest L5S sittings, on the seven numbers. They ran in other sittings, so a small move can be the day.
  - Only a move at p < 0.01 that is also outside every alpha control's range is called "gbb5 differs". Then gbb5's
    readings speak for gbb5 only.
  - Each instrument's cost stays valid either way: it's read against gbb5's own controls.
- **The readings** (reported, not tested), each from the starts that count:
  - m: `vmamap.py` over the maps, plus the clocked lines: the buffer pool's slack and the heap's pages by fill, in time
    from the black;
  - u: bytes a second by stretch (walk, load, after the black);
  - t: CPU ms a second per thread, by stretch;
  - s: `samples.py zones` with gbb5's ELF, by round. **Read zones only where "unplaced" is under 25%.** If it's more,
    frame pointers become the next build;
  - f: flash candidates per 10,000 frames, by stretch.

  The readers for u's and t's lines are written and tested (8 Dec): `eglog/uploads.py` and `eglog/threadcpu.py`,
  on lines built from gbb5's own format strings (`tests/test_gbb5_lines.py`). m's clocked line: `eglog/memmap.py` (`tests/test_memmap.py`), its maps `vmamap.py`.
- **Stop:** two crashes in an arm end that arm; the controls go on.

## Expected, written before start 1 (inferred, not measured)
- **Cost:**
  - u, t and f quiet (a counter or a clock read per call);
  - s quiet or a small fps cost while it samples (a signal every 5 ms on one thread at a time);
  - **m is the one most likely to cost.** Each map is built on the GPU thread, ~1 KB an allocation for ~5,000
    allocations. It may show in the after-black window worst. If it does, its readings still stand, as "with the map's
    own stalls".
- **Readings:**
  - **m:** the buffer pool's slack grows at the load and stays after it, in the hundreds of MiB, as in the cold maps
    of 17-20 Nov. If warm controls show tens of MiB instead, S1's target shrinks;
  - **t:** the back busy ~30-37 ms of each frame's wall time, the front mostly waiting;
  - **s:** Configure the largest step of `PrepareDraw` (the 11 Nov profile on T83: 37% of busy).

## What this can and can't see
It measures instruments on gbb5. It doesn't test a change to the emulator. It speaks for the gate load on this route,
handheld, from a warm start, through 5 minutes after the black. It doesn't speak for docked, long play or the picture.
