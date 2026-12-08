# run2651-fwct-wk-load

The frame wait (EDEN_UP_FRAME_WAIT_PROGRESS=15 with _IDLE_MS=4000) on cold town loads, K without and P with, on T217 and then on T191bsqW.

- **Kit:** fwct
- **Arm:** WK (K = v4.0d, warm)
- **Build:** T191bsqW
- **store_at_boot:** prep_5093ab9e new (0)
- **ended:** time limit (304 s)
- **Route:** route-lk-cold.txt (the lk walk to the town load, no shop waits)
- **Date:** 2026-12-07
- **Result:** WK (v4.0d), meant to be warm on CK2's store, but the store opened 'new (0)'. Store: prep_5093ab9e new (0 pipelines) (gate 6). Save load 23.9 s; the load mark (line 92) at 162.7 s; town load 20.2 s; worst frame 2,187 ms; 0 give-ups in the town window (1 in the run).
- **Counted:** no (store gate 6 (the store opened new); never counted)
