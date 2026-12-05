# run1144-p1-pipes-preload-all

One start of a standing kit: docked at 1x, standing still (outside the house, or at the heavy view in the first area).

- **Kit:** pipes-preload
- **Arm:** P1 (preload all pipelines at boot)
- **Build:** T126
- **store_at_boot:** no store line in the log
- **ending:** script_end, 300 s
- **script:** batch-live-stand-tracker-control-zelda-newgame-door-wait.txt
- **available_vram_gib:** 6.00
- **Route:** the door-wait route: a start in the house, the door, a short scene, then standing still outside the house in the first area
- **Date:** 2026-11-11
- **Result:** Ended at the script end after 300 s. no pipeline build logged while playing; the game started 8.0 s later than the second control and the heap held 96 to 128 MiB more. At the scene start it logged 25 driver out-of-memory requests, one refused image, 2 MiB available and a 520 ms frame. Standing mean 22.10 fps.
- **Counted:** yes
