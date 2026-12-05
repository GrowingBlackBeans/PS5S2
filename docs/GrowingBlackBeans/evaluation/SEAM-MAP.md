# The seam map: which STK number reads which part of the emulator (v2, 4 Dec 2026, after cycle 1; v1 kept in cycles/cycle-1/)

Every analysis in the pipeline uses this table to say where tension sits. A claim like "seam B is under tension after the
black" must point at a row here. Change the map only with a CYCLES.md entry, because changing it changes what every
earlier claim meant.

**The parts** (from our primer on the emulator, "The three jobs" and "Where the jobs meet"):
- **Job 1, the guest CPU:** the game's code on six JIT threads.
- **Job 2, the guest GPU:** the front (reads command lists), the back (records Vulkan work) and the PS5's GPU.
- **Job 3, the OS services:** files, decompression, audio, input, the display service.
- **Seam A, system calls:** the game asks the emulated kernel (CPU → OS).
- **Seam B, shared memory:** CPU writes the GPU cached, GPU writes the CPU reads (CPU ↔ GPU). Frame-ahead collisions (the flashes) live here.
- **Seam C, submits and syncpoints:** the game hands work to the GPU and waits for its signals (CPU → OS → GPU and back).
- **The pool:** the 12,352 MiB the emulator lives in. Not a seam: the resource all three jobs draw on. Where the memory wall shows.

| STK number (tool, field) | Domain | Reads | Coverage (snapshot 2026-12-04-1) | Caveat |
|---|---|---|---|---|
| fps, frame ms (eglog windows `fps`, `mean_ms`; scorer `win_*_fps`) | speed | the outcome of all parts | 1,611 runs with 5 s lines | instruments that cost fps lower it (profiler ~25%, I1's l and s ~0.6-0.8 fps) |
| game ms = frame − present wait (frame_split `game`) | speed | job 1 + seam A | field-route runs (595) | a subtraction: all game threads together |
| present wait (eglog `fence_ms`) | speed | seam C: the game waits for the syncpoint the back raises | 1,611 | says who waited, not on whom |
| back busy (eglog `back_busy_ms_per_frame`) | speed | job 2, the back; seam B's upload and tracking costs sit inside it (Configure) | ~900 runs with the split line | not split by the back's five steps |
| front waited, by site (eglog `front_waited_ms_per_frame`, `drains`) | speed | job 2, front ↔ back. Sites: list writers and DMA snapshot miss = seam B (GPU-written memory); acquire check/poll = seam C (semaphores) | ~900 | many tiny waits; cutting one moves it |
| GPU ms, GPU busy % (eglog `gpu_ms_per_frame`, `gpu_busy_pct`) | speed | job 2, the PS5's GPU | ~750 | placed in time since 4 Dec (STK fix); `EDEN_GPU_TIME` also counts uploads |
| GPU pass buckets (I1 `instruments.py passes`) | speed | uploads, ASTC, copies, downloads = seam B; render targets, compute = job 2 | 4 runs | batch-local reader; thin |
| regime (eglog) | speed | who paces: light = job 1, queued/heavy = job 2 | 1,611 | every alpha window is "heavy" |
| 1% low, worst frame (eglog windows `low1_ms`, `worst_ms`) | smooth | all parts | 1,611 | per window; a 5 s line can hide when in the window |
| hitch window share (analyze.py: windows eglog's `Run.hitches()` names, rule as of #66) | smooth | cause from eglog's rule: shader builds = job 2 (pipelines), stall or short load, GPU thread behind = seam C/job 2, else unattributed | 1,611 | counts windows, not frames |
| worst frame after the black (scorer) | smooth | the load: job 3 (files, zstd), the pool, job 2 (shaders) | 553 runs | checked 59/59 against eglog |
| flashes a minute (scorer) | smooth | seam B (frame-ahead collisions) | 4 runs | uncalibrated, log only |
| game speed (scorer column; I1 shape lines) | speed/smooth | job 1 pacing under ~20 fps | scorer 0; I1 4 runs | scorer never fills it |
| hitch ms a minute (scorer column) | smooth | (none) | 0 runs | scorer never fills it: use the hitch window share |
| graphics refusals (scorer) | stable | the pool: GPU-side memory said no | 2,002 | counted to script_done (checked 60/60) |
| largest free block, driver (scorer `largest_free_block_driver_min_mib`) | stable | the pool: the largest unbroken piece | 1,803 | checked 19/19 against memfree; the `_min_mib` column mixes census and driver sources: use the driver column |
| seconds under 16 MiB (scorer) | stable | the pool: time at the memory wall | 728 (mostly alpha) | census-based; census prints on triggers |
| OOM events (scorer `radv_oom_events`) | stable | the pool, at the driver | 2,002 | |
| load length (scorer `load_s`) | stable/speed | job 3 + the pool + job 2 shaders | 539 | field route only |
| survival, crash class (scorer; runner result.json) | stable | whatever died: the crash's thread names the part | 2,012 | the scorer can't see runner refusals (env not taken): prefer the runner's record where it exists |

**Silent parts:** seam A has no direct number in the corpus (only "game ms" and the old `EDEN_GBB_SVCPROF` runs). The
back's five steps, input lag and frame pacing within a window have none either. A claim about them is "silent", not
"quiet".

## Changes in v2 (after cycle 1)
- **The hitch window share** is the share of windows eglog's `Run.hitches()` names, read from eglog's own output (the
  rule lives in eglog only). The rule as revised in #66: a frame ≥ 100 ms and ≥ 2× the window's mean without that frame; stall windows (a frame of 500 ms or more, 20+ frames) reported as "stall or short load"; "GPU thread behind" when the wait is ≥ 100 ms, or ≥ 20 ms and 1.5× the usual wait nearby (the play windows within 60 s). The first v2 draft (2.5× the mean with the worst
  frame) is retired.
- **The GPU pass buckets, the front's states and game speed** now have an STK reader: `eglog/probes.py`. They are still
  in 4 runs only.
- **Survival:** `stk/runner_record.py` reads the runner's own record, which outranks the scorer's where it exists. The
  scorer now also reads `crash-summary*.txt` (5 GHB crashes it used to miss).
- **Cache:** "warm store, driver cold" is its own class (44 runs in cycle 1 behaved as cold).
- **Era:** era rule v2 (`tools/snapshot_lib.py`) reads dated version strings, T tags and packed build records. Cycle 1's
  v1 put 758 runs in "unidentified".

