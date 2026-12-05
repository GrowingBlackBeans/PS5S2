# Deltas (c): each new batch or measurement against CURRENT.md

Append only. Each entry:
- **date and batch;**
- **snapshot** (it holds the batch);
- **what was measured;**
- **the claims in (a) it touches;**
- **the verdict:** confirms, sharpens, contradicts, or outside (a);
- **whether it triggers a full cycle.** A contradiction, or a changed measured claim, triggers one.

## 4 Dec 2026: batches DG and I1 (read before the pipeline existed; inputs to cycle 1)
- **Snapshot:** snapshots 2026-12-04-2 to -4 hold DG's 19 starts and I1's 36 (both
  sittings).
- **Measured:**
  - DG: D's guest-write wait (2 s instead of 10) on the clean seed, 4 g against 12 eligible controls.
  - I1: three log-only probes (CPU pairs, list-wait states, frame shape and per-pass GPU time), 4 each against 6
    controls.
- **Claims in (a) they touch:**
  - DG: the stable crash kinds (its 3 controls that crashed at ~380 s are the "second kind": one address, no
    refusals).
  - I1: the speed rows on the front's states and the GPU pass buckets (the 4-run thin claims), and game speed.
- **Verdict:** inside cycle 1. Their batch calls stand: DG "not repeated here"; I1, the probes' costs (pair probe none
  seen; list-wait ~0.6 fps; pass timer ~0.8 fps). They add no contradiction to (a).
- **Full cycle triggered:** no.

(Batch 9B, running on 4 Dec night, is the first delta read against cycle 1.)
