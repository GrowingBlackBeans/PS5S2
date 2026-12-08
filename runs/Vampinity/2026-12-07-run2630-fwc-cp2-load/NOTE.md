# run2630-fwc-cp2-load

The frame wait (EDEN_UP_FRAME_WAIT_PROGRESS=15 with _IDLE_MS=4000) on cold town loads, K without and P with, on T217 and then on T191bsqW.

- **Kit:** fwc
- **Arm:** CP2 (P = v4.0e, 'cold')
- **Build:** T191bsqW
- **store_at_boot:** prep_5093ab9e new (0)
- **ended:** time limit (606 s)
- **Route:** route-lk-cold.txt (the lk walk to the town load, no shop waits)
- **Date:** 2026-12-07
- **Result:** P (v4.0e), 'cold' copy: the new empty store and no driver cache, but T191bsqW took the kept shader set and vulkan pipeline cache (PrepareKept: reused, crossed build, probes 256), so this was not the slow cold case. Store: prep_5093ab9e new (0 pipelines) (gate 6). Save load 25.3 s; the load mark (line 92) at 163.4 s; town load 19.6 s; worst frame 2,878 ms; 0 give-ups in the town window (1 in the run).
- **Counted:** no (store gate 6: the start took the kept pipeline records, so it was not the cold case the kit asked about; never counted)
