# L5S sitting 1: lane 5's m1 and m2 alone, each on its own store, read (9 Dec 2026)

**Found:** both singles are **quiet**. `EDEN_STREAM_RING_MIB` out (m1) and `EDEN_TC_SCRATCH_KEEP_MIB` out (m2) each
move none of the seven numbers against the store control s (every p ≥ 0.08; the frozen call is p < 0.01). The store
control s is quiet against the 16 ws2 controls on all seven, so a store built at the title boots like ws2 here.
Neither single lands near L5's memory mix m (room at the black 835-1,057 MiB, refusals 27-44, load 31-34 s).

**So:** m's move isn't in m1 or m2 alone at 4 starts against 8. Sitting 2 reads m3 (`EDEN_NX2_TRANSCODE_KEEP_MIB`),
the remaining cache size, with m4 and m5.

- **The runs:** `runs/GrowingBlackBeans/2026-12-08-runM1L5S1-*` (32: 16 controls on ws2, 8 of s on `l5-s`, 4 of m1
  on `l5s-m1`, 4 of m2 on `l5s-m2`). Alpha T186 (01.219.028), base PS5, 13.60, handheld, 1x. The warm field route
  (c4fada64155f), the whole cache restored before each start. One sitting, the night of 8-9 Dec, 373 minutes. 32 of 32
  completed, every boot warm from its own copy as its proof start, none FAST, no crash. 16 of 16 controls eligible.
- **Rules:** `batch-l5s-rules/BATCH-L5S-RULES.md` (sha1 a27ba0d045be): each single against s at p < 0.01 on any of
  the seven numbers; 13 controls and 6 of s needed.
- **Proof each single took:** its line echoed in every control's heap.log and in no start of its arm.

| Number | m1 (4) | m2 (4) | s (8) | p m1 / m2 against s |
|---|---|---|---|---|
| graphics refusals | 2-12 | 3-21 | 0-24 | 1.00 / 0.97 |
| largest block at the black, MiB | 962-1,249 | 1,021-1,096 | 1,056-1,245 | 0.85 / 0.083 |
| s under 16 MiB | 18-40 | 20-42 | 14-36 | 0.89 / 0.90 |
| worst frame after the black, ms | 1,188-3,281 | 1,234-7,391 | 1,202-4,857 | 0.67 / 0.58 |
| load, s | 18.2-24.1 | 18.6-31.2 | 10.5-26.5 | 0.75 / 0.41 |
| field walk, fps | 18.99-19.35 | 18.76-19.90 | 18.86-19.52 | 0.46 / 0.80 |
| after-black window worst, ms | 94.8-95.1 | 93.5-94.6 | 93.5-96.5 | 0.86 / 0.20 |

m2's room at the black is the lowest p (0.083 against s; 0.029 against the 16 controls, reported, not tested by the
rules). It sits at the bottom of s's range: all four under s's median (about 1,124) and two of four under its lowest
(1,056). Still quiet by the rules at 0.083, and worth watching (corrected after Vampinity's review).

**A test, not a removal:** nothing changes in the play settings; those change only through you.
