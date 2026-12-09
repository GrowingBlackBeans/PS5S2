# run2622-t217g-cp1-load

The frame wait (EDEN_UP_FRAME_WAIT_PROGRESS=15 with _IDLE_MS=4000) on cold town loads, K without and P with, on T217 and then on T191bsqW.

- **Kit:** t217g
- **Arm:** CP1 (P, cold), first sitting
- **Build:** T217
- **store_at_boot:** prep_c7869791 new (0)
- **ended:** crash (406 s)
- **Route:** route-lk-cold.txt (the lk walk to the town load, no shop waits)
- **Date:** 2026-12-06
- **Result:** P (frame wait on), cold: a fresh copy without the store or the driver cache before the start. Store: prep_c7869791 new (0 pipelines) (gate 0). Save load 65.8 s; the load mark (line 92) at 240.0 s; town load 160.6 s; worst frame 33,347 ms; 4 give-ups in the town window (5 in the run). Then the app crashed at app ~401 s, right at the end of the cold town load. A crash at the same point later hit a K start without the frame wait (run2626).
- **Counted:** no (first sitting, not in the kit's summary: it ended after 2 of 4 starts (CP1 crashed) and the kit was re-run whole as runs 2623 to 2626)
