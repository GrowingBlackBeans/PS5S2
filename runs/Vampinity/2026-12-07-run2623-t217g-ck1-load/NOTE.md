# run2623-t217g-ck1-load

The frame wait (EDEN_UP_FRAME_WAIT_PROGRESS=15 with _IDLE_MS=4000) on cold town loads, K without and P with, on T217 and then on T191bsqW.

- **Kit:** t217g
- **Arm:** CK1 (K, cold)
- **Build:** T217
- **store_at_boot:** prep_c7869791 new (0)
- **ended:** time limit (602 s)
- **Route:** route-lk-cold.txt (the lk walk to the town load, no shop waits)
- **Date:** 2026-12-07
- **Result:** K, cold: a fresh copy without the store or the driver cache before the start. Store: prep_c7869791 new (0 pipelines) (gate 0). Save load 74.9 s; the load mark (line 92) at 265.6 s; town load 148.6 s; worst frame 26,611 ms; 11 give-ups in the town window (17 in the run).
- **Counted:** yes
