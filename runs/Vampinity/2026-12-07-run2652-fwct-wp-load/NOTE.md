# run2652-fwct-wp-load

The frame wait (EDEN_UP_FRAME_WAIT_PROGRESS=15 with _IDLE_MS=4000) on cold town loads, K without and P with, on T217 and then on T191bsqW.

- **Kit:** fwct
- **Arm:** WP (P = v4.0e, warm)
- **Build:** T191bsqW
- **store_at_boot:** prep_5093ab9e reused (1218)
- **ended:** time limit (305 s)
- **Route:** route-lk-cold.txt (the lk walk to the town load, no shop waits)
- **Date:** 2026-12-07
- **Result:** WP (v4.0e) warm on CK2's store. Store: prep_5093ab9e reused (1218 pipelines) (gate 0). Save load 24.2 s; the load mark (line 92) at 147.3 s; town load 19.6 s; worst frame 2,182 ms; 0 give-ups in the town window (1 in the run).
- **Counted:** no (the warm pair is not judged: its K start (WK) had store gate 6)
