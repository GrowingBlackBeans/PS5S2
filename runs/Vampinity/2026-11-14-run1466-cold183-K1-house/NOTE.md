# run1466-cold183-K1-house

One start of the early 14 Nov probe kits (handheld, 1x): frame-ahead variants, a shader cold start, guard probes or a graphics scale tier.

- **Kit:** cold-house
- **Arm:** K (cold: no graphics pipelines built at boot, shader set on, counting only)
- **Build:** T183/T184
- **store_at_boot:** prep_5093ab9e reused (78722)
- **ending:** script_end, 183 s
- **script:** see script.txt
- **available_vram_gib:** 6.00
- **Route:** the house-door route: continue the save, leave the house, a short walk in the town
- **Date:** 2026-11-14
- **Result:** Ran to the end of the house-door route (183 s). 730 pipelines were made in play, all served from the kept store: none translated on the drawing thread, none refused, about 0.6 s of drawing-thread time in all, worst single build 5.2 ms. The game was up in 19.6 s against 39.8 s for the control. Median 31.7 fps. Worst frames after the door and in the town 158 ms (control 150 ms); the house load itself is 1035 ms in every start.
- **Counted:** yes
