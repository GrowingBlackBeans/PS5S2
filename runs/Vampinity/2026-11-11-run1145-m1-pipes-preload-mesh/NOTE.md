# run1145-m1-pipes-preload-mesh

One start of a standing kit: docked at 1x, standing still (outside the house, or at the heavy view in the first area).

- **Kit:** pipes-preload
- **Arm:** M1 (preload all pipelines plus the mesh cache)
- **Build:** T126
- **store_at_boot:** no store line in the log
- **ending:** script_end, 299 s
- **script:** batch-live-stand-tracker-control-zelda-newgame-door-wait.txt
- **available_vram_gib:** 6.00
- **Route:** the door-wait route: a start in the house, the door, a short scene, then standing still outside the house in the first area
- **Date:** 2026-11-11
- **Result:** Ended at the script end after 299 s. no pipeline build logged while playing; the game started 5.6 s later than the second control, heap +32 to +64 MiB; one driver out-of-memory request, served. The mesh cache added nothing over preload-all. Standing mean 22.37 fps.
- **Counted:** yes
