# run2341-n4-c4-C4-load

The single-compile JIT switch in a long session (22 Nov): T201 with play settings v4.0b, docked, 4 against 4, about 10 minutes in the town.

- **Kit:** n4
- **Arm:** C4 (control + EDEN_UP_JIT_GROUP_STATS=1)
- **Build:** T201
- **store_at_boot:** prep_5093ab9e reused (78740)
- **ending:** script_end, 837 s
- **script:** route-n4-town-walks.txt
- **available_vram_gib:** 6.00
- **Route:** town walk route (N4): field, big load, then about 8 minutes in the town with a short walk every 2 minutes
- **Date:** 2026-11-22
- **Result:** ran to the script end, clean. JIT pool peak 480 MiB, 114,794 lost compiles; late free memory 6 / 6 MiB. Its end look differs from the other seven: whether it walked like them is for the video.
- **Counted:** yes
