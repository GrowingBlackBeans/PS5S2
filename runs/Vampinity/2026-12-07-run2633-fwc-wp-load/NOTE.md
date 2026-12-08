# run2633-fwc-wp-load

The frame wait (EDEN_UP_FRAME_WAIT_PROGRESS=15 with _IDLE_MS=4000) on cold town loads, K without and P with, on T217 and then on T191bsqW.

- **Kit:** fwc
- **Arm:** WP (P = v4.0e, warm)
- **Build:** T191bsqW
- **store_at_boot:** prep_5093ab9e reused (1548)
- **ended:** time limit (303 s)
- **Route:** route-lk-cold.txt (the lk walk to the town load, no shop waits)
- **Date:** 2026-12-07
- **Result:** WP (v4.0e) warm on CK2's store, after WK. Store: prep_5093ab9e reused (1548 pipelines) (gate 0). Save load 24.6 s; the load mark (line 92) at 171.1 s; town load 16.2 s; worst frame 690 ms; 0 give-ups in the town window (1 in the run). The kit's warm-pair line with WK: no cost seen warm (one pair, a screen; WP ran second, on the store WK had grown).
- **Counted:** yes
