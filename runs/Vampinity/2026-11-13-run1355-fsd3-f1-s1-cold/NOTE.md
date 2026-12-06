# run1355-fsd3-f1-s1-cold

One start from the first-start rounds: cold means empty caches, warm means the caches the earlier start of the batch left, on the settings named in the arm.

- **Kit:** door-d3
- **Arm:** f1 fix arm (cold, EDEN_NX2_RADV_COPY_PROP_FREE=1)
- **Build:** untagged (13 Nov build a)
- **store_at_boot:** no store line in the log
- **ending:** script_stopped, 193 s
- **script:** zelda-continue-door-stand60-wait240.d3.txt
- **available_vram_gib:** 6.00
- **Route:** the short door route with a longer house wait
- **Date:** 2026-11-13
- **Result:** The same eight compiles peaked at 78 to 89 MB instead of 347 to 909 MB, heap never above 1,658 MiB, load to house 76 s (control 88 s). Stopped at the same door look as the control.
- **Counted:** yes
