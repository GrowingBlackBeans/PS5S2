# run2647-fwct-ck1-load

The frame wait (EDEN_UP_FRAME_WAIT_PROGRESS=15 with _IDLE_MS=4000) on cold town loads, K without and P with, on T217 and then on T191bsqW.

- **Kit:** fwct
- **Arm:** CK1 (K = v4.0d, true cold)
- **Build:** T191bsqW
- **store_at_boot:** prep_5093ab9e new (0)
- **ended:** time limit (605 s)
- **Route:** route-lk-cold.txt (the lk walk to the town load, no shop waits)
- **Date:** 2026-12-07
- **Result:** K (v4.0d), true cold: no store, no driver cache, no shader set and no vulkan*.bin (no kept pipeline records taken). Store: prep_5093ab9e new (0 pipelines) (gate 0). Save load 67.4 s; the load mark (line 92) at 251.7 s; town load 153.7 s; worst frame 27,779 ms; 13 give-ups in the town window (19 in the run).
- **Counted:** yes
