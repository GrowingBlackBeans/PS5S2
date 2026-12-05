# run1356-fsd3-f2-s1-cold

One start from the first-start rounds: cold means empty caches, warm means the caches the earlier start of the batch left, on the settings named in the arm.

- **Kit:** door-d3
- **Arm:** f2 fix arm (cold, EDEN_NX2_RADV_COPY_PROP_FREE=1)
- **Build:** untagged (13 Nov build a)
- **store_at_boot:** no store line in the log
- **ending:** script_end, 215 s
- **script:** zelda-continue-door-stand60-wait240.d3.txt
- **available_vram_gib:** 6.00
- **Route:** the short door route with a longer house wait
- **Date:** 2026-11-13
- **Result:** Fix arm, script end at 215 s. Every mesh compile at or under 91 MB, heap never above 1,384 MiB, load to house 73 s. The only one of the three to open the door and stand outside.
- **Counted:** yes
