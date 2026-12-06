# run1354-fsd3-c0-s1-cold

One start from the first-start rounds: cold means empty caches, warm means the caches the earlier start of the batch left, on the settings named in the arm.

- **Kit:** door-d3
- **Arm:** c0 control (cold, no fix switch; EDEN_UP_NEW_WAIT_MS=2000 + EDEN_UP_BIG_STACKS=1 + EDEN_UP_BUILD_BURST_LOG=1)
- **Build:** untagged (13 Nov build a)
- **store_at_boot:** no store line in the log
- **ending:** script_stopped, 209 s
- **script:** zelda-continue-door-stand60-wait240.d3.txt
- **available_vram_gib:** 6.00
- **Route:** the short door route with a longer house wait
- **Date:** 2026-11-13
- **Result:** Control. Mesh compile peaks of 909, 909, 909, 531, 526, 514, 358 and 347 MB inside the driver; heap grew to 2,458 MiB in the load. It reached the house but the door look timed out one step short of the door, so no door load. No crash.
- **Counted:** yes
