# run1468-cold183-K2-house

One start of the early 14 Nov probe kits (handheld, 1x): frame-ahead variants, a shader cold start, guard probes or a graphics scale tier.

- **Kit:** cold-house
- **Arm:** K (cold: no graphics pipelines built at boot, shader set on, counting only)
- **Build:** T183/T184
- **store_at_boot:** prep_5093ab9e reused (78722)
- **ending:** script_end, 182 s
- **script:** see script.txt
- **available_vram_gib:** 6.00
- **Route:** the house-door route: continue the save, leave the house, a short walk in the town
- **Date:** 2026-11-14
- **Result:** Ran to the end (182 s). 722 pipelines made in play, all from the store, none translated on the drawing thread, none refused, about 0.6 s in all, worst single build 4.9 ms. Up in 16.6 s. Median 30.7 fps. Worst frames after the door and in the town 180 to 193 ms against 150 ms for the control, with a batch of 30 to 50 pipelines landing in the same seconds. Lowest free memory of the three (274 MiB).
- **Counted:** yes
