# run1357-fs16-r1-s1-cold

One start from the first-start rounds: cold means empty caches, warm means the caches the earlier start of the batch left, on the settings named in the arm.

- **Kit:** v16-v17
- **Arm:** cold full first start (EDEN_UP_NEW_WAIT_MS=2000 + EDEN_NX2_RADV_COPY_PROP_FREE=1)
- **Build:** untagged (13 Nov build a)
- **store_at_boot:** no store line in the log
- **ending:** script_end, 603 s
- **script:** zelda-first-start-watch-wait-30s.v6.txt
- **available_vram_gib:** 6.00
- **Route:** New Game, the whole opening watched, out of the house door, then a stand outside
- **Date:** 2026-11-13
- **Result:** Script end at 603 s. Largest mesh compile 91 MB, no memory wait and no heap failure; outside, the largest free block fell to 12 MiB and one driver out-of-memory was recovered.
- **Counted:** yes
