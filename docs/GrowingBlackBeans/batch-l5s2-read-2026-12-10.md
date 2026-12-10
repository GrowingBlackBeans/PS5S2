# L5S sitting 2: lane 5's m3, m4 and m5 alone, each on its own store, read (10 Dec 2026)

**Found:** m3 and m4 are **quiet**. **m5 moved.** With `EDEN_PS5_LAZY_PRESENT` taken out (m5), three numbers moved
against the store control s, all for the worse:
- the pool sits under 16 MiB two to four times as long;
- the load at the black runs about 10 s longer;
- the worst frame after the black is longer.

Speed doesn't change. `EDEN_NX2_TRANSCODE_KEEP_MIB` out (m3) and `EDEN_GMMU_SPARSE` out (m4) move none of the seven.
s is quiet against the 16 ws2 controls on all seven again.

**So:** most of L5's memory-mix move (m) is m5's. By the rules the line **does work on this route**. Nothing changes in
the play settings, and a single isn't split further. The rules' written expectation, that one or two of m1-m3 would carry
m's move, was wrong. Sitting 3 reads m6 (`EDEN_VMA_BLOCK_MIB`), the last m single.

- **The runs:** `runs/GrowingBlackBeans/2026-12-09-runM1L5S2-*`. There are 36:
  - 16 controls on ws2 and 8 of s on `l5-s`;
  - 4 each of m3 on `l5s-m3`, m4 on `l5s-m4` and m5 on `l5s-m5`.

  The conditions are as in sitting 1:
  - alpha T186 (01.219.028, compile time Nov 14 2026 23:24:15), base PS5, 13.60, handheld, 1x;
  - the warm field route (c4fada64155f), with the whole cache restored before each start.

  One sitting, the night of 9-10 Dec, 419 minutes. 36 of 36 completed. Every boot came from its own copy, as its proof
  start did. None was FAST, and nothing crashed. 16 of 16 controls are eligible.
- **Base check** (`tools/GrowingBlackBeans/stk/base_check.py`, MEASURING.md §1a): `36 of 36 on the control's base`.
- **Rules:** `batch-l5s-rules/BATCH-L5S-RULES.md` (sha1 a27ba0d045be) with `BATCH-L5S-AMENDMENT-1.md` (sha1
  f89b53c13b86, frozen before this sitting): three singles in one sitting, order
  `CsCaCbCdsCsCbaCdsCCsdCabCsCsdCbCaCsC` (a m3, b m4, d m5). Each single is called against s at p < 0.01 on any of the
  seven numbers. A read needs 13 controls and 6 of s.
- **Proof each single took:** its line is echoed in every control's heap.log and in no start of its arm.

| Number | m3 (4) | m4 (4) | m5 (4) | s (8) | p m3 / m4 / m5 against s |
|---|---|---|---|---|---|
| graphics refusals | 1-14 | 1-8 | 13-46 | 0-33 | 0.94 / 0.90 / 0.016 |
| largest block at the black, MiB | 1,068-1,375 | 894-1,235 | 1,004-1,091 | 958-1,361 | 0.71 / 0.23 / 0.049 |
| s under 16 MiB | 20-32 | 20-36 | **48-116** | 14-32 | 0.76 / 0.24 / **0.0020** |
| worst frame after the black, ms | 1,063-3,940 | 1,148-1,954 | **4,555-9,488** | 1,212-7,176 | 0.91 / 0.93 / **0.0061** |
| load, s | 19.7-22.4 | 16.8-21.6 | **28.6-33.3** | 18.4-27.2 | 0.86 / 0.69 / **0.0020** |
| field walk, fps | 18.79-19.34 | 18.95-19.16 | 18.57-19.50 | 18.68-19.59 | 0.96 / 0.53 / 0.78 |
| after-black window worst, ms | 94.0-95.2 | 93.6-95.8 | 94.0-95.9 | 93.4-95.6 | 0.36 / 0.87 / 0.51 |

m5's distinct failed shapes are 3-12 against s's 0-4 (p 0.008, reported beside the tries). So this isn't "retries
moved, not memory moved". Against the 16 controls (reported, not tested), m5's five memory numbers sit at p 0.0002-0.007.

**Chance:** a false move is a single that moves on one number near 0.01. m5 moved on three: two at the floor a 4-v-8
test can reach (0.0020), and one at 0.0061.

**After-black window worst (Vampinity's question on #102):** the median, over the 5 s `nx2:vi2` lines, of each window's
worst frame. It counts the scorer's after-the-black window: from 70 s after the load's low point to script_done + 10 s
(eglog `probes.marks`, on the app clock). It doesn't count every window after line 92, which takes in the rough first
minute.

**A test, not a removal:** nothing changes in the play settings; those change only through you.
