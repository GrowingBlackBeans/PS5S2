# run2621-t217g-ck1-load

The frame wait (EDEN_UP_FRAME_WAIT_PROGRESS=15 with _IDLE_MS=4000) on cold town loads, K without and P with, on T217 and then on T191bsqW.

- **Kit:** t217g
- **Arm:** CK1 (K, cold), first sitting
- **Build:** T217
- **store_at_boot:** prep_c7869791 new (0)
- **ended:** time limit (601 s)
- **Route:** route-lk-cold.txt (the lk walk to the town load, no shop waits)
- **Date:** 2026-12-06
- **Result:** K, cold: a fresh copy without the store or the driver cache before the start. Store: prep_c7869791 new (0 pipelines) (gate 0). Save load 75.9 s; the load mark (line 92) at 261.7 s; town load 156.5 s; worst frame 35,749 ms; 11 give-ups in the town window (17 in the run).
- **Counted:** no (first sitting, not in the kit's summary: it ended after 2 of 4 starts (CP1 crashed) and the kit was re-run whole as runs 2623 to 2626)
