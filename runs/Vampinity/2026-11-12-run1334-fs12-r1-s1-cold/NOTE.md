# run1334-fs12-r1-s1-cold

One start from the first-start rounds: cold means empty caches, warm means the caches the earlier start of the batch left, on the settings named in the arm.

- **Kit:** untagged-v12
- **Arm:** r1 cold (r1 settings + EDEN_UP_BUILD_BURST_LOG=1, a log-only measuring line; empty caches)
- **Build:** untagged (12 Nov build)
- **store_at_boot:** no store line in the log
- **ending:** script_end, 604 s
- **script:** zelda-first-start-watch-wait-30s.v6.txt
- **available_vram_gib:** 6.00
- **Route:** New Game, the whole opening watched, out of the house door, then a stand outside
- **Date:** 2026-11-12
- **Result:** Cold start that reached the script's end (604 s), with both door surges (+576 and +544 MiB), 1 refused image and the thinnest outside memory of the surviving cold starts (median 34 MiB). The new measuring lines were written to no collected log, so the question it was meant to answer (which thread asks for the wave) is not answered.
- **Counted:** yes
