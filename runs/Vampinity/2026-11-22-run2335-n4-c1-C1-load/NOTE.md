# run2335-n4-c1-C1-load

The single-compile JIT switch in a long session (22 Nov): T201 with play settings v4.0b, docked, 4 against 4, about 10 minutes in the town.

- **Kit:** n4
- **Arm:** C1 (control + EDEN_UP_JIT_GROUP_STATS=1)
- **Build:** T201
- **store_at_boot:** prep_5093ab9e reused (78740)
- **ending:** script_end, 824 s
- **script:** route-n4-town-walks.txt
- **available_vram_gib:** 6.00
- **Route:** town walk route (N4): field, big load, then about 8 minutes in the town with a short walk every 2 minutes
- **Date:** 2026-11-22
- **Result:** ran to the script end, clean. JIT pool peak 496 MiB, 118,168 lost compiles; late free memory (median) 8 MiB in one piece, 8 in total.
- **Counted:** yes
