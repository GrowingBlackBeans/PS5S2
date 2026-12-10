# EglantinePS5 log lines: what they mean

A field guide for people and agents reading Ocarina of Time runs. Each entry: the line, the switch that turns it on, what it measures, units, what it costs, and how it has misled us before. `eglog.py families RUN` lists which of these a run has.

Where things are: `eden_log.txt` (everything below unless noted), `stderr.log` (GPU time, heap and memory census, JIT memory), `logs/boot-trace.txt` (build, firmware, startup), sampler `.bin` files (need the build's ELF to read).

## Definitions used by every tool

- **Play window:** a 5 s window under 45 fps with at least 40 frames and no frame of 500 ms or more. Over 45 fps is menus or the intro (vblank-paced at 60).
- **Regime**, by the present's fence wait per frame and the back's idle time:
  - **light:** wait under 1 ms and the back idle 20% or more. The game's own CPU sets the pace.
  - **queued:** wait under 1 ms but the back over 80% busy. The GPU side throttles the game through the command queue without a present wait; seen at heavy stands. "No wait" does not always mean CPU-bound.
  - **mid:** wait 1-5 ms.
  - **heavy:** wait 5 ms or more. The GPU side sets the pace.
- **Phase** (hand-played routes): the door is the first window after 35 s with a frame of 300 ms or more. Standing runs from 10 to 60 s after the door, walking from 70 s after it.
- **Era:**
  - **full-wait:** `EDEN_NX2_FRAMES_AHEAD` is not 1, or standing fence wait is over 15 ms (our runs before 9 Nov);
  - **ahead-1:** frame-ahead.

  Never pool the two eras.
- **Back busy:** 1000 minus "back idle" from the split line (one line per 10 s; a window takes the line covering its midpoint), divided by fps. No profiler needed.
- **Never regress frame time on work per frame.** Both are divided by fps, so they correlate by construction. Use per-second rates or the fence-wait model: wait ≈ 0.89 × back busy/frame + 0.60 × host GPU/frame − 31 ms.

## Frame rate and pacing

**`nx2:vi2 5 s: N frames, F fps, mean M ms, 1% low L ms, worst W ms, fence X ms`**
- Switch: always on.
- What: one line per 5 s of presents. `fence` is how long each present waited for the previous frame's GPU work, in ms per frame.
- Cost: none.
- Pitfalls: the first windows after a scene cut include the load. Fps differs by about ±1 between runs of the same setup; use two or more runs per side (`abcompare.py`).

**`nx2:vi2 present #N fence (id, value) now V, waited U us`**
- Every 600 presents. A spot check of a single present's wait.

## The GPU thread (split front/back)

**`GPU split per second: back idle B ms, R ring words, front waited W ms, <site> ms (n/s, longest ms), ...`**
- Switch: `EDEN_NX2_SPLIT_WAITS=1`. Logged every 10 s.
- What it measures:
  - back idle: the back waiting for work from the front;
  - ring words: the volume of GPU-thread work;
  - front waited: the front waiting for the back to catch up ("drains"), broken down by site.
- Sites:
  - `dma snapshot miss`: a macro reads memory that no DMA snapshot covers;
  - `list writers`: a command-list entry waits for earlier dispatches and copies;
  - `acquire check`, `acquire recheck`, `acquire poll`: semaphore acquire reads;
  - `macro dma read`: macro DMA reads, only without the snapshot;
  - `map`: GPU memory maps.
- Cost: small.
- Pitfalls:
  - Drains are short, 10-120 µs, and there are hundreds per frame. Cutting one site moved the wait to the next site (run 33), and cutting several at once starved the back (G2).
  - A heavy frame is about back busy plus 12 ms that isn't overlapped.

**`GPU thread per second: | zone ms (n/s) | ...` and `GPU back thread per second: ...`**
- Switch: `EDEN_NX2_GPU_PROFILE=1`.
- What: exclusive time per zone on the front and on the back.
- Cost: **about 20% fps**. It reads the clock around about 150k zones a second.
- Pitfalls: it inflates the back's per-draw zones. P5 made the back look saturated when it is really about 30% idle. Use it for proportions only, never for absolute ms, and never compare its fps with other runs.

**`EDEN_GBB_BACK 5 s (ms per s): busy, waiting, idle hook; kinds; anchor`**, plus `EDEN_GBB_BACK calls` and `EDEN_GBB_BACK methods`
- Switch: `EDEN_GBB_BACK_CALLS=1` (patch 0921).
- What: the back's time per ring-entry kind, per method (by engine, inclusive) and per call thunk. Thunk addresses are offsets from `GbbBackCalls::Anchor`; resolve them with `nm` on that build's ELF.
- Cost: **about 25% of the back thread's time** (measured 13 Nov, `runGT1` against `runGP1` at two matched stops: +23% and +26%). It costs fps only where the back sets the pace (-12.7% at a heavy stop, -0.9% at a light one). Counts are good; absolute times are inflated by about a quarter.

**`Graphics pipeline built on the GPU thread in X ms: <on disk, not built at boot | mesh, not in the disk cache | ...>`**
- Switch: always on.
- What: a shader pipeline built while playing, which stalls the frame.
- Pitfalls: about two thirds of all frames of 100 ms or more in play coincide with these. Boot preparation (`PrepareKept` lines) never converges: each run hits mostly new hashes.

**`Shader preparation: N pipelines known, M left to prepare ...`** (`PrepareKept`)
- Switch: `EDEN_UP_SHADER_PREP=1`.
- What: the boot-time pipeline preparation.

## Vitals and timeline (patches 0922/0923)

**`EDEN_GBB_VITALS t_ms= frames= fps= frame_p50_ms= frame_p99_ms= frame_max_ms= present_wait_ms= back_busy_ms_s= front_wait_ms_s= front_waits_s= ring_kwords_s= gpu_busy_ms_s= gpu_subs_s= shaders= shader_ms= fence_pops_s=`**
- Switch: `EDEN_GBB_VITALS=1`. One line per second from the present thread, all on one clock. `gpu_busy` needs `EDEN_GPU_TIME=1`; the front waits need `EDEN_NX2_SPLIT_WAITS=1`.
- Use: per-second rates (never divide by fps to get "per frame" and then regress against fps). `eglog.py` joins them to windows and regimes (`summary()["vitals"]`).
- Cost: relaxed atomic adds at existing hooks; one clock read per back batch and per fence pop. Expected under 1%, to be measured.

**`EDEN_GBB_TIMELINE: N events (D dropped) from S s for L s written to /data/eglantineps5/logs/gbb-timeline-<pid>.bin`**
- Switch: `EDEN_GBB_TIMELINE=<start s>,<seconds>` (seconds up to 60), counted from the first present.
- What: every present (begin, after its waits, end), every front wait on the back (site, start, end), every back batch (start, end, ring words), guest syncpoint increments, fence pops and shader builds, in a 1M-event ring. Copy the `.bin` with the logs; read it with `timeline.py` (per-frame table, Perfetto trace).
- Cost: during the window, one clock read and a 24-byte store per event; the file write at the end makes one hitch. Keep the window inside a stretch you aren't measuring fps on, or accept one slow frame.

## Flight recorder, effective env, markers (patch 0923, UNTESTED on a console)

**`EDEN_GBB_FLIGHT: frame of X ms at S s; last 2 s (N events) written to /data/eglantineps5/logs/gbb-flight-<pid>-<k>.bin`**
- Switch: `EDEN_GBB_FLIGHT=<ms>[,<dumps>]`, for example `100` or `100,8`; overrides `EDEN_GBB_TIMELINE`.
- What: the timeline's events go into a circular ring from the first present. When a frame takes `<ms>` or more, the last 2 s go to a file (at most `<dumps>`, 5 s apart). Read the files with `timeline.py`.
- Cost: as the timeline, all session long, plus a hitch for each file written, after the hitch it records.

**`EDEN_GBB_ENV count=N KEY=VALUE ...`**
- Logged once at the first present, whenever vitals, timeline or flight is on.
- Lists every EDEN_, RADV_, MESA_ and ACO_ variable the process really had. `checkrun.py` compares it with env.txt exactly.

**`EDEN_GBB_MARK n=K`**
- Touchpad + R3 on the controller (headless pad.cpp). Neither button reaches the game while the chord is held.
- Press it when you see a flash or start walking. It also goes into the timeline and flight ring.

## Host GPU

**`EDEN_GPU_TIME wall_ms busy_ms submissions max_ms ...`** (in heap.log on the alpha, else in stderr; the lines carry no timestamps, so eglog places each one in time: below)
- Switch: `EDEN_GPU_TIME=1`.
- What: host GPU busy time per ~5 s, covering upload and graphics submissions.
- Pitfalls: the lines have **no timestamps**. Treat a single window as approximate and a regime average as reliable.
- **Alignment (fixed 4 Dec 2026).** eglog used to count the lines back from the session's end, one per window. The
  GPU lines keep a ~5 s clock through loads that log one long frame line, so on cold starts every line before the
  load landed on the wrong window: cold field walks read 1-12 ms a frame against about 30.
  - Now, when the lines are in heap.log (the alpha), each is placed in time: by its running wall clock, its place
    among heap.log's `EDEN_VULKAN_FRAME` blocks (read in one pass with full patterns, so a truncated or prefixed line
    is skipped), and a fit of those blocks to eden's 5 s lines. The fit compares each block's fps with the
    overlap-weighted fps of the windows it covers; of equally good shifts it keeps those that match the most blocks,
    then takes the middle.
  - In stderr only (or a heap.log with under 6 frame blocks), the GPU clock's end is anchored at the last window,
    then shifted up to ±7.5 s to the most negative busy/fps correlation. With nothing to fit, or no negative
    correlation, it stays at the end.
  - If the heap fit is rejected (no shift within 5 fps), the GPU time isn't placed and `gpu_align` says so.
  - Each window gets the GPU busy time that overlaps it.
  - `Run.gpu_align` (and `summary()["gpu_align"]`) says which way a run was placed and how well, with a warning when
    few blocks matched or the line order is inconsistent. `gpu_offset_s` is the shift in seconds.
  - Test: `tests/test_gpu_align.py`.

## Game threads (guest)

**`EDEN_GBB_SVCPROF t<id> T ms, F frames (ms/frame): in svc S ms (/frame), outside O ms (/frame); top SVCs | waits at ... | wakers`**
- Switch: `EDEN_GBB_SVC_PROFILE=<tid,...>` (patch 0913).
- What: per guest thread, time inside kernel calls versus running game code, per frame; the addresses it waits on; who wakes it.
- Threads: main t86; pool A t152-156; pool B t157-162; zstd streaming t101; name lookup t177 (low priority, about 700 ms/s in the background).
- Pitfalls: "outside SVC" includes JIT and emulator callbacks.

**`EDEN_GBB_COST t<id> ms per frame: write cb, write lock, read cb, mem cb, jit compile`**
- Switch: `EDEN_GBB_COST=1` (patch 0917), with SVC_PROFILE.
- What: host time in GPU-page callbacks and JIT memory callbacks.

**`guest threads t=Ns processes=1` + `Application tid=.. core=.. state=.. pc=..`** (core.cpp)
- Watchdog snapshots of every guest thread: where each was at that moment.

## Frame-ahead, guard and stale data

**`EDEN_UP_AHEAD_GUARD: last 300 presents: armed N (M while one was still armed), pages, ...`** and **`EDEN_UP_AHEAD_GUARD copies: C pages copied before a write (.. a guard, most P of 2048), the pool was full F times; ... of N pages first read with a guard up, U were not in it`**
- Switch: `EDEN_UP_AHEAD_GUARD=2|3`.
- What: the copy guard's work.
- Pitfalls: "not in it" counts guess misses, which are not necessarily stale reads.

**`OverwriteCheck present #N wall MS: ahead writes, ahead reads (by kind); early writes`**, plus `OverwriteCheck 5 s` and `... by binding`
- Switch: `EDEN_NX2_OVERWRITE_CHECK=1` (patches 0907/0912 add kinds and bindings).
- What: buffer reads of bytes written after the frame was presented. "Early writes" are CPU writes over GPU results whose download hasn't landed yet.

**`GbbAheadAudit present #N wall MS [behind]: tex, desc, handle, cpu reads ...`** and **`GbbAheadAudit 5 s`**, plus `landings` lines
- Switch: `OVERWRITE_CHECK` with patches 0918/0920.
- What: stale texture, descriptor and handle reads; frames that ran ahead with the GPU behind; fence downloads that changed guest bytes.
- Cost: the landing compare is expensive (it reads every downloaded byte).
- Pitfalls: "cpu reads in flight" counts all trapped reads of GPU-written memory, including ones answered from earlier downloads; it is not a stale-read count.

**`ReadbackWait 5 s: increments, held, ...`**
- Switch: `EDEN_NX2_READBACK_WAIT=1|2|3`.
- What: guest syncpoint increments held until downloads land.
- Pitfalls: mode 1 doesn't hold semaphore releases, about 15-21k per 5 s during downloads.

## Memory and streaming

- **`Texture cache last 600 frames: created N images, deleted M (...)`** and **`... N uploads from guest memory, M MiB`**: texture churn. Walking: about 2,000+ images and 1.3-1.5 GB uploaded per 600 frames; standing: almost none.
- **`Live switches: phase N 'label' ended after S s: F frames ... = X fps ...`**: in-run A/B phases (`EDEN_UP_LIVE_SWITCHES`). The most precise A/B instrument: A/A noise about ±0.5 fps. Compare with `abcompare.py --live`.

- **`VMA heap 1: usage U MiB of budget B MiB, VMA blocks`**: GPU memory.
- **`Memory margins: base, out of memory, block slack`**: texture cache headroom.
- **`Buffer cache: N buffers M MiB`**.
- **`Native zstd: calls, MiB decompressed on the host in ms`**: needs `EDEN_UP_OOT_NATIVE_ZSTD`.
- **`OoT resource poll backoff: walks in 10 s, avg walk us, slept`**: needs `EDEN_UP_OOT_POLL_BACKOFF`.
- In stderr: **`EDEN_HEAP_SITE`**, **`EDEN_AREA_EVICT frame N: images`**, **`EDEN_JIT_MEMORY`**, **`RADV_PSN_MEMORY`**, all from Vampinity's memory work.

### `EDEN_RADV_OUT_OF_MEMORY` stops at 64 — it is a cap, not a count

`headless/performance.cpp` prints this line only for the first 64 calls per process
(`static std::atomic<unsigned> logged; if (logged.fetch_add(1) < 64)`). **A run reporting 64 is
reporting "at least 64".** In the archive, 26 of the 51 runs that print the line at all sit exactly at
64, and no run anywhere reports more — the signature of a ceiling.

The uncapped totals exist: `radv_oom_callbacks`, `radv_oom_covered` and `radv_oom_short`, printed every
10 s as `EDEN_UP_RADV_OOM_LEND … N callbacks (C covered, S short)`. They are only kept when the lend
switch is non-zero, and **no archived run has it on**, so the true count is unavailable for the whole
corpus so far. Turning it on is a one-line, measurement-only change.

Never put a raw count of these lines in a results row without marking it censored at 64. See
`EglantinePS5-package/findings/findings-2026-11-16-oom-count-is-capped.md`.

### The largest free block — two lines, two clocks (read this before using either)

Both of these carry the number the memory wall is actually about: the **largest free block**, not the
total free. `headless/performance.cpp` says so in its own comment. We read it as the total on 15 Nov
2026 and published a wrong conclusion twice in one day.

- **`RADV_PS5_MEMORY t_s=N pool_mib=12352 available_mib=X driver_mib=... retired_mib=... ` + per-category fields**
  — the driver's accounting, printed about every 10 s. `available_mib` is the largest free block.
  **In 1,160 of the 1,324 packed run folders** (88%). Read it with **`memfree.py`** (ours).
- **`EDEN_MEM_CENSUS n= why= t_s= largest= low= mark= ... target=`** — the emulator's own census,
  every ~2 s *and on every low*; `why=` says what triggered it. **In 91 runs** (7%). Read it with
  Vampinity's `tools/Vampinity/anatomy/memmap.py`, which also gives the holder table.
  `EDEN_MEM_CENSUS_POOL` on the next line splits the pool by holder.

**The two are on different clocks.** `EDEN_MEM_CENSUS t_s=` is the **script clock** (the one
`EDEN_TEST ... at=` uses); `RADV_PS5_MEMORY t_s=` is the **app clock** (the one `eden_log.txt`'s
`[ seconds]` uses). The offset is the `EDEN_GUEST_START` stamp in `eden_log.txt` — 40.2 s in run1590,
10.6 s in run1637 — so two readings with the same `t_s` can be forty seconds apart. `memfree.py` reads
that stamp and converts; only 47 of the 90 runs that carry both lines carry the stamp.

**They agree on value, not on extremes.** Over 2,888 paired readings the per-run median difference is
0 MiB (exactly 0 in 34 of 47 runs), but a run's *minimum* differs because the census samples ~5× more
often and catches dips the driver line misses: median 0, 87% within 64 MiB, worst 300 MiB. The driver
line's per-run minimum is **biased high**. Always record which line a number came from, and never mix
the two inside one column. Full numbers:
`EglantinePS5-package/findings/findings-2026-11-16-second-memory-reader.md`.

**`EDEN_REFUSED_POOL 12352 MiB in all, [at least ]F MiB free in B blocks after Q questions: the largest L MiB, M2 MiB in blocks of 2 MiB or more, M16 MiB of 16 MiB or more; ...`** (added 8 Dec 2026)
- Switch: none; the alpha prints it at a refusal (`headless/performance.cpp`, ReportPool), throttled like the other refusal lines.
- What: a walk of the pool's free space at that moment: the total free, how many pieces, the largest, and how much is in pieces of 2 and 16 MiB or more. "at least": the walk stopped early, so the figures are lower bounds.
- Reader: `poolwalk.py` (`walks`, `show`, `bins`; test `tests/test_poolwalk.py`). No time on the line: each walk takes the `t_s` of the last `RADV_PS5_MEMORY` line before it (app clock); the black is memfree's. A walk printed after that line but before the marker shares the black's time; it is marked `before_black` by log order and never counted after the black (review of #92).
- Pitfalls: a sample of refusals, never a count (count `graphics_refusals`); a run without refusals has no walk, which is no reading, not "no fragmentation".
- Found 8 Dec over 479 warm alpha field-route runs (405 with walks): about 20 s after the black the whole pool has a median **7 MiB free in ~261 pieces, the largest 0 MiB**, nothing in pieces of 2 MiB or more. At a refusal the pool is used up; the slack is inside the holders (VMA blocks, heap), which only the census and the VMA dumps see.

## Build and session

- **`logs/boot-trace.txt`:** `diagnostic build <version> (<build time>), firmware sdk_version 0x..., pid N`. The pid ties sampler files to the session.
  **The version alone does not identify a build:** T185 and T186 are both `01.219.028`, and 74 of our 9 Nov runs say `01.219.028` too. Use the eboot hash (T186 is sha16 `97bdd9ecea13cfe2`) or the build time, which the boot trace also prints.
- **`EDEN_GBB: position invariant on, colour NaN guard on`**: the AMD fixes are active.
- **Menu settings** are in **stderr**, `[EglantinePS5] launch: ...` lines: renderer, console mode (Handheld or Docked), resolution and output, and `Performance: block list, async shaders, fast GPU, unsafe CPU (= the menu's Faster CPU emulation), unsafe DMA, reactive flushing, skip invalidation`. `eglog` reads them into `run.menu`. The `Profile:` line can hold an account name; the packer redacts it.

## Known blind spots (what no log tells us yet)

1. Per-frame order of events across the game, the front, the back, the host GPU and fences. This is the open question in the heavy views.
2. Where in the game the player is (scene or room). Design in `docs/GrowingBlackBeans/toolkit-roadmap.md`.
3. When the player saw a flash: patch 0923 adds a touchpad + R3 marker (untested).
4. The effective env with defaults (patch 0923 adds `EDEN_GBB_ENV`, untested).
5. GPU time with timestamps.
6. Several switches leave no trace in the log (`EDEN_GBB_GUARD_EARLY`, `EDEN_UP_AHEAD_ALWAYS`, `EDEN_GBB_TRUST_COPY`), so `checkrun.py` can't verify them.

## Demand at the guest boundary (patch 0934, and upstream's submission stats)

**`EDEN_GBB_GPFIFO: last 10 s channel N entries E, words W, headers H`**, plus an `all channels` line
- Switch: `EDEN_GBB_GPFIFO=1` (patch 0934, beside `EDEN_NX2_FETCH_COUNT` in `RecordParsedEntry`).
- What: GPFIFO entries and words the game submitted, per channel, every 10 s. Divide vitals' ring words by it (`anatomy.py gpfifo`): above about 1.2 the front is amplifying the game's demand; below, the demand is the game's own.
- Cost: a few counter adds per entry. Not measured on its own; every counts run since 13 Nov carries it, so they compare with each other.
- Seen: 0.73-0.86 at four Kokiri stops in `runGP1` and `runGS1`. The back gets fewer words than the game sends.

**`EDEN_UP_SUBMIT_STATS in X s, N frames: M submissions: <site> n (k waits for the GPU x ms, j waits to be submitted y ms), ...; w waits for a submission gave up after 20 ms`**
- Switch: `EDEN_UP_SUBMIT_STATS=1` (upstream).
- What: host GPU submissions by the code that asked for them, and the waits on each. Read with `anatomy.py submits` (self-checks that the sites add up to the total).
- Cost: **about 2%** (measured 13 Nov, `runGS1` against `runGP1`: -2.0% fps at a heavy stop, 0.0% at a light one).
- Pitfalls: the "fence" waits for the GPU (7.6-15.8 ms a frame in Kokiri) are on `GPUFencingThread`, not on the back thread, so they are not on the back's critical path. Don't add them to back time.

## The allocator's maps: `mkw-vma-<pid>-<tag>.json` (8 Dec 2026)

- **What:** VMA's detailed JSON (`vmaBuildStatsString`): every block of every memory type and pool, every allocation
  in it (`IMAGE_OPTIMAL`, `BUFFER`) and every free range (`FREE`), with offsets and sizes. Written in the console's
  `logs/` folder, announced in stderr by `MKW_VMA_MAP tag=<tag> bytes=<n> written=1`.
- **Who writes one (alpha T186):**
  - `EDEN_UP_AREA_VMA_SNAPSHOT=1` (patch 0731, **on in the control**): when the allocator holds over 512 MiB that no
    census field names, at most 3 a session, tags 900001-900003, after the line `EDEN_UP_AREA_VMA_SNAPSHOT <n>: ...`;
  - `EDEN_UP_VMA_SLACK_MAP=<MiB>` (patch 0886, **not in the control**): in a quiet moment with the pool short and
    block slack over <MiB>, tags 90001<n>.

  Both need `EDEN_UP_MEM_CENSUS=1`.
- **Cautions:**
  - **Trigger bias:** a map exists only at a stressed moment.
  - **Leftovers:** the console's `logs/` folder keeps maps from earlier processes (runPlay6/logs holds 15 from 6 pids),
    and the stderr has no pid. A map is placed only when its tag is in exactly one stderr line and one file.
  - **No time on the line:** a map takes the `t_s` of the last `RADV_PS5_MEMORY` line before it.
- Reader: `vmamap.py` (`show`, `map`, `sum [--placed]`; test `tests/test_vmamap.py`).

## The stack sampler's windows: `sample-<pid>-<window>-<thread>.bin` (8 Dec 2026)

- **What:** `headless/mkw_native_sample.inc` (in the alpha). A helper thread signals one worker every 5 ms; its handler
  copies the pc, 64 stack words and a frame-pointer chain of up to 24. Header: magic `MKWSAMP2`, pid, target, samples,
  sample size, code start and end, signals sent, window ms, stack bounds, words, frames (13 u64). The
  `-blocks.bin` files beside them are not windows.
- **Switches:** `EDEN_SAMPLE_THREADS=GPUBack,GPU` (names: CPUCore_0-5, GPU, GPUBack; not VulkanWorker), plus
  `EDEN_SAMPLE_START_S` (90), `EDEN_SAMPLE_COUNT` (6000, ~30 s) and `EDEN_SAMPLE_ROUNDS` (2). Off in the control.
- **Cautions:**
  - **Built without frame pointers** (`EDEN_SAMPLER_FRAME_POINTERS` defaults off), the callers come from scanning
    64 stack words. Deep calls lose their outer frames.
  - **Leftovers:** the console's logs/ folder keeps windows of earlier processes.
  - **Build match:** a window reads only with its own build's ELF (the code size must match .text). The alpha's ELF
    is `eps5-build-tree/symbols/T186-alpha-llvm-pie.elf`.
- Reader: `samples.py` (`report`, `zones`, `check`; test `tests/test_samples.py`). `busy_share` counts unplaced samples as not busy, so it reads low by up to the unplaced share; `busy_placed_share` is busy among placed samples (review of #92). Report both.

## a186-gbb5's own lines (8 Dec 2026; the build's README has the switches)

- **`EDEN_UP_UPLOAD_BYTES window_ms=W calls=C copies=K bytes=B largest=L mapped=M`** (stderr; `on: every 5 s` once).
  The buffer cache's uploads from guest memory, from the uploading thread, at most every 5 s, only while uploading.
  No time on the line. Reader: `uploads.py`.
- **`EDEN_UP_GPU_THREAD_CPU name=N cpu_ms=C wall_ms=W calls=K`** (heap.log; `on: name=N` once per thread). The thread's
  own CPU clock since its last line, for GPU, GPUBack and VulkanWorker. `cpu_ms=-1`: the firmware's clock check
  failed. No time on the line; wall_ms gives each thread a running clock. Reader: `threadcpu.py`.
- **`EDEN_UP_MEM_MAP_EVERY <n>: vma blocks …, used …, slack …; separate pools (MiB blocks/used/slack): buffers …,
  sparse pages …, trimmed images …; heap space pages empty=p/MiB lt5=… 5_25=… 25_50=… 50_90=… ge90=…; arena pages …`**
  (stderr), with maps for the first `EDEN_UP_MEM_MAP_EVERY_MAX`. Reader: `memmap.py`; maps: `vmamap.py`.

## The game's own CPU per frame: `guestcpu.py` (9 Dec 2026)
heap.log's 5 s blocks (`EDEN_VULKAN_FRAME`, then `EDEN_GUEST_RUN tid=cpu_ms/n` and `EDEN_PERF_IDLE`) carry no eden_log
clock. `guestcpu.py` places them on eglog's 5 s windows by the fps sequence (the shift with the smallest mean fps gap,
printed as fps-gap; above ~1 fps the placement is suspect) and sums the field walk's blocks per frame: all guest threads,
t86 (main), t146-156 and t157-162 (the two worker pools), host idle, plus the walk's length from `stretch.py`. Ported
from the 9C read (8 Dec), where it found +2.0 ms a frame in the game's workers (p 0.002); test `tests/test_guestcpu.py`.
