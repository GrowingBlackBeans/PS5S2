# run2648-fwct-cp1-load

The frame wait (EDEN_UP_FRAME_WAIT_PROGRESS=15 with _IDLE_MS=4000) on cold town loads, K without and P with, on T217 and then on T191bsqW.

- **Kit:** fwct
- **Arm:** CP1 (P = v4.0e, true cold)
- **Build:** T191bsqW
- **store_at_boot:** prep_5093ab9e new (0)
- **ended:** time limit (606 s)
- **Route:** route-lk-cold.txt (the lk walk to the town load, no shop waits)
- **Date:** 2026-12-07
- **Result:** P (v4.0e), true cold: no store, no driver cache, no shader set and no vulkan*.bin (no kept pipeline records taken). Store: prep_5093ab9e new (0 pipelines) (gate 0). Save load 66.3 s; the load mark (line 92) at 246.2 s; town load 150.7 s; worst frame 25,066 ms; 4 give-ups in the town window (6 in the run).
- **Counted:** yes
