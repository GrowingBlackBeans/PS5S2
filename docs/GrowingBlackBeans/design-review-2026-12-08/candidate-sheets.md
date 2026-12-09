# Candidate sheets: what each prototype changes, what proves it, what kills it, its bound (8 Dec 2026)

Desk work for the prototyping discussion (8 Dec):
- **Ranking:** the register's rows (`register.md` (beside this file)), ranked stable, then fast, then smooth. S4 (the
  refusal fit) is left out: it's batch RF in phase 4.
- **Sizes:** from our sizing reads of 8 Dec, reads 1-5.
- **Labels:** measured and inferred are labelled in each sheet.
- **None of these is built.** gbb5's instruments (`a186-gbb5.md`, beside this file) and batch IN
  (`BATCH-IN-RULES.draft.md`) come first where a sheet says so.

**How every prototype is tested (unless its sheet says otherwise):**
- a new build line from the alpha (`a186-gbbN`), the change behind its own switch, off by default, with a first-use log
  line;
- rules frozen before the first start;
- 4 v 4 to screen, then 8 v 8 to confirm on the warm field route, ws2, handheld;
- the seven numbers, p < 0.01, survival read apart;
- a change that moves the shader store gets a store control (lane 5's method);
- "**no number worse**" means none of the seven moves the wrong way at p < 0.01.

**Two kinds of prototype:**
- **A spike** answers one question ("is the bound real?") as cheaply as possible. It may break things the question
  doesn't need (flashes, picture), is never a candidate for play, and is thrown away.
- **A candidate** is the real change, built to stay.

---

## S1′. Stop small buffers pinning the buffer pool's blocks (stable)

**What it changes.**
- **The pool:** the buffer cache's device buffers live in a separate VMA pool of 16 MiB blocks (`DeviceBuffers`,
  created by the port's allocator).
- **The problem:** after a load, a few small buffers survive in each block and hold it open.
- **Three ways in, cheapest first:**
  1. **Spike:** that pool's block size from 16 to 4 MiB (one constant). A 64 KiB survivor then pins 4 MiB, not 16.
  2. **Candidate A:** buffers under 1 MiB go to a pool of their own with small blocks, so they never share a block with
     the big ones.
  3. **Candidate B:** compact the pool in a quiet moment (VMA's defragmentation on that pool only). The buffer cache
     must copy each moved buffer on the GPU and swap its handle, so this is the hard one.

**Bound it can't beat:**
- **Measured, cold and arm starts:** that pool's slack. In the 10 maps with over 100 MiB of slack it's 147-687 MiB
  (median 316), and packing it would free 120-664 (median 300). 10 maps, 17-23 Nov envs (read 5).
- **Measured, warm controls (182):** all VMA slack 5 minutes after the black is 645 MiB (528-822). How much of that is
  this pool is **unknown until batch IN's arm m**.
- **The ceiling is the pool's slack**, and only if the freed blocks go back to the system pool and not into VMA's
  budget.

**What proves it:**
- the pool's slack at script end (gbb5's `EDEN_UP_MEM_MAP_EVERY`) down by at least 150 MiB;
- **and** at least one of: graphics refusals down, seconds under 16 MiB down, or the largest block at the black up;
- p < 0.01, no number worse.

**What kills it:**
- **IN's arm m shows little to win:** in warm controls the pool's slack stays under 100 MiB from the black to 5 minutes.
  The cold maps were the exception, and S1′ shrinks to nothing.
- **Or the space doesn't reach the wall:** the slack falls but refusals, time under 16 MiB and the largest block don't
  move. Then the freed blocks don't reach the pool where the wall is, and S1 goes back to the heap's 290 MiB.

**Needs first:** batch IN (arm m: the warm controls' pool slack over time).

**Risk:**
- smaller blocks mean more allocations and a little more CPU per allocation;
- candidate B moves buffers the GPU may be reading (frame-ahead collision);
- crash risk at the load if a pool change refuses where the old one didn't.

**Existing:**
- VMA 16 → 8 MiB in the control (the default pools only; it never touched this pool);
- VMA_TRIM no lead (3 v 3);
- `BUDGET_FREE_PIECES` parked;
- Vampinity's memory programme. Fragmentation was waveydude's.

---

## S3. Stop the few huge single requests (stable)

**What it changes:** the requests too big to fit once the pool is broken up, made smaller:
- the 12288² shadow map at half size (Vampinity's T191-hs: 288 → 72 MiB);
- the 288 MiB zero-depth clear (his padded depth square, live in v4.0d);
- the 171 MiB buffer, once named.

**Bound it can't beat (inferred):**
- about 216 MiB off the shadow map, plus whatever the depth square saves;
- more to the point, **those requests can't be met at all** once the largest block falls under their size. The largest
  block at the black is 1,203 MiB (833-1,372), falling to ~35 MiB at the wall.

**What proves it:**
- graphics refusals or the worst frame after the black down, p < 0.01, no number worse;
- **and a picture check:** A/B capture stills of the shadows at the route's stops. Vampinity's A/B capture pages;
  `refshot` is phase 6's.

**What kills it:**
- no number moves, because the freed space is absorbed elsewhere before the load;
- or the shadow difference is visible in the stills at play distance.

**Needs first:** nothing new. The half-size map is built (T191-hs, his line) and needs porting to the alpha line.

**Risk:** shadow detail. A request the game makes elsewhere at full size.

**Existing:** Vampinity's T191-hs, built, never run; the find was waveydude's.

---

## S2. Keep no host copies of GPU-only images (stable)

**What it changes:** images that only the GPU writes and the CPU never reads back (render targets nothing downloads)
get no host-side copy. Today they're kept, and grow after the black.

**Bound it can't beat:** measured, 182 controls: GPU-written images hold 390 MiB at the black and 716 MiB 5 minutes
later. The growth is 326 MiB, and the ceiling is the 716 if none needs a copy.

**What proves it:**
- the census's `target` MiB at script end down by at least 150;
- seconds under 16 MiB or refusals down;
- p < 0.01, no number worse;
- **no picture change:** flash count (1211) and stills, on the route and in one long play.

**What kills it:**
- a readback the game does need: anything that breaks in the picture (camera, a screenshot-like effect, a later area);
- or the copies turn out to be needed for the "stale target" path. The 1,192 → 1,014 stale-target test showed only part
  of them can go.

**Needs first:** nothing new for the route; one long play for the picture.

**Risk:** picture.

**Existing:** stale targets measured (1,192 → 1,014 without). Vampinity's area.

---

## F1. Overlap the relay safely (fast)

**What it changes:**
- **Today:** the game, the back and the PS5's GPU take turns on one frame (full wait). About 17-31 ms of every frame
  is lost to the turns.
- **Overlap:** lets them work on different frames.
- **The flashes come from seam B:** the front reads memory the GPU's earlier work is still writing.
- **The redesign:** a guard built around those reads, not added after the fact. The front's two seam-B wait sites (the
  DMA snapshot miss, 8.7 ms a frame; list writers, 5.1) get their answers without waiting for the back to finish.

**Bound it can't beat (measured inputs, inferred bound):**
- `max(game, back, GPU)`: walk 18.45 → **32.7 fps**; after the black 14.0 → **24.7** (the GPU's own 40.6 ms there);
- older builds' frame-ahead got +12-25% (era C, few runs), and the back grew to the limit (82-87% busy).

**What proves it:**
- **The spike** (frame-ahead on, guards off, flashes allowed) answers "how much of the 32.7 is real on the alpha?". It's
  worth a candidate if it reaches **at least 22 fps on the walk** (+20%).
- **The candidate:** walk fps up, p < 0.01, with the flash count (1211) **no higher than the control's**. The after-black
  window worst is not worse.

**What kills it:**
- the spike gets under +12% (no better than old frame-ahead): overlap is capped by the back, and **F3 or F6 come before
  F1**;
- or the flashes can't be brought to the control's count without giving the gain back.

**Needs first:**
- the flash counter on the build (gbb5 carries it; batch IN measures its warm cost);
- batch IN's arm t (the back's own CPU time) to see the back grow under overlap.

**Risk:** flashes, the biggest. Memory: two frames in flight hold more.

**Existing:**
- frame-ahead + guards (187-191 flashes in 150 s);
- waveydude's two-frame guard (24.9 against 17.2, one run, never flash-counted);
- the park wait (+2.5 fps docked).

Vampinity's frame-ahead, with us.

---

## F2. Less GPU work after the black (fast)

**What it changes:** the two GPU-side leads, each behind its own switch on the alpha line:
- Vampinity's feedback views;
- waveydude's depth-feedback recheck.

**Bound it can't beat:**
- **Measured:** after the black the PS5's GPU takes 40.6 ms a frame (479 runs). 30 fps needs it under 33.
- **Their builds, measured, in town:** feedback views +28%, GPU busy 41-44% → 24-28%; the recheck +31-36%.
- **Inferred:** past ~37 ms the back (37.4) becomes the limit, so alone it can't beat ~27 fps after the black without F3.

**What proves it:** in the after-black window, GPU ms a frame (`EDEN_GPU_TIME`) and fps up, p < 0.01. The after-black
window worst is not worse (the stalls). The flash count is not higher.

**What kills it:**
- the stalls (3 of 6 in town with feedback views) on the control route;
- or GPU time falls and fps doesn't, because the back is the limit. Then it waits for F3.

**Needs first:** nothing new. The ports exist on their lines.

**Risk:** stalls; long submissions (the recheck).

**Existing:** both on Vampinity's and waveydude's builds. Vampinity's area; the recheck was waveydude's.

---

## F3. A cheaper back (fast)

**What it changes:** the back's cost per draw inside `PrepareDraw`:
- the per-binding work in Configure;
- the two cache locks taken on every draw;
- whichever step the sampler names.

**Bound it can't beat:**
- **Measured:** the back's busy time is the floor where it's the limit: stops C and D (36-38 ms back, 27.6 and 26.1 fps
  bounds) and the village (28-29 ms).
- **On the walk the GPU is level with it** (30.4 against 30.6). A cheaper back alone buys nothing there; it buys room
  for F1.
- **The size of each step:** silent until batch IN's arm s.

**What proves it:**
- the back's own CPU time (`EDEN_UP_GPU_THREAD_CPU name=GPUBack`) down by at least 3 ms a frame on the walk, p < 0.01;
- fps up where the back is the limit (one of the Kokiri stops or the village; their routes exist);
- no number worse.

**What kills it:**
- the sampler shows Configure under ~20% of the back's busy time. Then the target is another step, and this sheet is
  rewritten for it;
- or "unplaced" stays over 25% even with frame pointers, so the steps can't be sized.

**Needs first:** batch IN (arm s with gbb5's ELF: the steps; arm t: the back's clock).

**Risk:** small. Configure's caches are hot code; a wrong cache key is a picture bug.

**Existing:** fast draw (+0.04 fps); our frame anatomy (13 Nov); the 11 Nov sampler profile on T83 (Configure 37% of
busy). Ours.

---

## M1. Keep the store's pipelines through play (smooth)

**What it changes:**
- **Today:** the eviction rule drops a pipeline unused for 9,000 frames, so the field walk rebuilds pipelines the store
  had: in a long play, 2,495 of 6,717 builds.
- **Kept:** pipelines from the store are exempt (or the rule only acts under memory pressure). Then a route's spike
  windows that are builds go.

**Bound it can't beat (measured):**
- about 30% of the walk's windows spike;
- a store's records bring builds from ~1,200 to 2 (Vampinity: ~6,600 records, 2 builds; 0 records, ~1,200);
- **the ceiling is the share of spikes that are builds**, which the hitch rule reads.

**What proves it:**
- builds in play and the walk's spike windows down, p < 0.01;
- the largest block at the black and refusals **not worse**, because kept pipelines hold memory.

**What kills it:**
- kept pipelines cost memory where it hurts most (largest block at the black down, refusals up);
- or the spikes stay, so they weren't builds.

**Needs first:** nothing new. **It moves the store**, so it gets a store control (lane 5's method).

**Risk:** memory at the load.

**Existing:** the 9,000-frame rule; Vampinity's store guard (T221p). Vampinity's area.

---

## The order these point to (inferred)

1. **Batch IN first.** It decides whether S1′ is a 300 MiB lever or a small one, and which step F3 is.
2. **The cheapest proofs next:**
   - S1′'s spike (one constant);
   - S3 (built on his line);
   - S2.

   All three are stable work, the agreed first domain.
3. **F1's spike in parallel.** It's the only way to learn whether the biggest bound is real on the alpha. It needs
   the flash counter's warm cost (IN, arm f).
4. **F3 and F2 after IN and F1's spike**, depending on what limits the frame once overlap is tried.
5. **M1 last.** It's smooth, the third domain, and needs a store control.
