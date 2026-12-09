# run2625-t217g-cp2-load

The frame wait (EDEN_UP_FRAME_WAIT_PROGRESS=15 with _IDLE_MS=4000) on cold town loads, K without and P with, on T217 and then on T191bsqW.

- **Kit:** t217g
- **Arm:** CP2 (P, cold)
- **Build:** T217
- **store_at_boot:** prep_c7869791 new (0)
- **ended:** time limit (602 s)
- **Route:** route-lk-cold.txt (the lk walk to the town load, no shop waits)
- **Date:** 2026-12-07
- **Result:** P (frame wait on), cold: a fresh copy without the store or the driver cache before the start. Store: prep_c7869791 new (0 pipelines) (gate 0). Save load 66.2 s; the load mark (line 92) at 247.3 s; town load 148.6 s; worst frame 24,761 ms; 4 give-ups in the town window (6 in the run).
- **Counted:** yes
