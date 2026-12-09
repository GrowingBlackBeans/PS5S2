# 9c step 2, batch 9C: the 25 memory lines off together, docked, read (8 Dec 2026)

**Found:** taking out the 25 memory lines phase 4 called quiet handheld **slows the field walk docked**: 18.33 fps
against 18.76 (−0.43, −2.3%), p 0.0002, **lower than 16 identical controls** (this sitting's 8 and D0's 8, same env,
route and store; p 0.0002 against all 16). Inside this sitting the ranges don't overlap, but D0's controls ran
18.17-19.18 and 3 of them fall inside q's range (17.98-18.43). **Memory didn't move:** refusals, room at the black,
time under 16 MiB, the worst stall and the load are all quiet. No crash.

**Walk length** (after review of #95): q's walks took longer, a median 78 s against 70 s for the 16 controls (the
walk window, 8 s after the route's line 46 to line 92), and longer walks run slower in both groups (r −0.70 in q,
−0.68 in the controls). It isn't only that: among walks of 72 s or less, q's 3 starts (18.32-18.43) are still lower
than the 12 controls' (p 0.002). Whether the longer walks are a cause or a sign of the slower game isn't settled
here; 9CF's report gives walk length per start.

**So:** 9C is **moved**, and by its frozen call 9c splits by memory family. The split's rules are frozen too
(`batch-9cf-rules/`, sha1 ea090ce78f2d): six families, each out alone, 4 starts each against 12 docked controls.

- **The runs:** `runs/GrowingBlackBeans/2026-12-08-runM19C-*` (16: 8 controls, 8 of q). Alpha T186 (01.219.028), base
  PS5, 13.60, the app's menu docked, 1x. The warm field route (c4fada64155f), whole cache restored from ws2 before
  each start. All 16 booted `Console mode: Docked`, reused ws2 with 0 left, completed, none FAST. 8 of 8 controls
  eligible (the rules need 7).
- **Rules:** `batch-9c-rules/BATCH-9C-RULES.md` (sha1 36b382875b32). Order `C q q C q C C q q C C q C q q C`.
- **Proof q took:** none of the 25 echoed in any q start's heap.log, all 25 in every control; the pipeline gate's line
  in every control and no q start.

| Number | q (8) | Controls (8) | p |
|---|---|---|---|
| field walk, fps | 17.98-18.43 (18.33) | 18.61-19.00 (18.76) | **0.0002** |
| after-black window worst, ms | 97.2-108.5 | 97.6-99.5 | 0.027 |
| worst frame after the black, ms | 4,306-9,955 | 4,801-9,866 | 0.069 |
| load, s | 43.7-57.6 | 48.4-78.6 | 0.11 |
| s under 16 MiB | 188-280 | 84-274 | 0.13 |
| largest block at the black, MiB | 836-1,224 | 900-1,126 | 0.65 |
| graphics refusals | 10-74 | 19-92 | 0.95 |

**Against what we wrote before start 1:** we expected memory to move toward less room and the walk to stay put. The
opposite happened. Handheld 9B leaned the same way on the walk (n slower, p 0.063, not called), so "quiet handheld" for
these lines means "under what 4-8 starts see", not "no effect".

**Where the time goes (desk read of the 16 logs; inferred, not a test):**
- On the walk, back busy, GPU per frame, the front's waits, pipelines built, texture-cache work and decompression are
  all unchanged. Each frame is 1.4 ms longer and the back idles that much more.
- **The game's own CPU per frame is up 2.0 ms (85.1 against 83.2, +2.4%, p 0.002)**, from heap.log's `EDEN_GUEST_RUN`
  placed on the walk: worker pool A +0.9 ms (p 0.006), pool B +0.7 (p 0.04), main thread +0.1 (p 0.08).
- **First suspect: JIT and kernel.** `JIT_PAGE_REUSE` (nearby guest accesses share one page lookup) is on in every
  control (its counter is in heap.log) and off in every q start. A ~2% slowdown spread over the worker code is what
  losing it would look like. The smaller JIT caches with `JIT_CACHE_MIB` out never filled or cleared, so size alone
  shouldn't cost time. But L7W's g (page reuse alone, handheld, 4 starts) wasn't called (p 0.093), so it may be only
  part of the 0.43.
- **Second: heap** (`HEAP_KEEP_ARENAS` off could slow allocation in services the game's threads call). **Last:
  pipelines and the texture cache**: both would show as back-thread work, which didn't change.

The split reports guest CPU per frame for every start beside its seven numbers, so it checks this read: a family that
slows the walk without raising guest CPU would contradict it.

**A test, not a removal:** nothing changes in the play settings; those change only through you.
