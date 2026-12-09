# run2632-fwc-wk-load

The frame wait (EDEN_UP_FRAME_WAIT_PROGRESS=15 with _IDLE_MS=4000) on cold town loads, K without and P with, on T217 and then on T191bsqW.

- **Kit:** fwc
- **Arm:** WK (K = v4.0d, warm)
- **Build:** T191bsqW
- **store_at_boot:** prep_5093ab9e reused (1536)
- **ended:** time limit (304 s)
- **Route:** route-lk-cold.txt (the lk walk to the town load, no shop waits)
- **Date:** 2026-12-07
- **Result:** WK (v4.0d) warm on CK2's store. Store: prep_5093ab9e reused (1536 pipelines) (gate 0). Save load 23.9 s; the load mark (line 92) at 166.2 s; town load 25.3 s; worst frame 4,110 ms; 1 give-up in the town window (2 in the run).
- **Counted:** yes
