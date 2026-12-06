# run1536-loadwinb185-CB1-close10

One start of the T185 kits of 14 Nov (handheld, 1x): a load-window arm, a frame-ahead on or off arm, a frame-wait cap or a chip-wait counter arm.

- **Kit:** loadwin-b
- **Arm:** CB (RLOB with the window closing after 10 quiet s: EDEN_UP_GPU_READ_THROUGH_LOADS_CLOSE_S=10)
- **Build:** T185
- **store_at_boot:** prep_5093ab9e reused (78723)
- **ending:** script_end, 493 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** the route from the field to the area past the field, without the stand
- **Date:** 2026-11-14
- **Result:** Got through, graphics thread never waited (a JIT thread waited 2.1 s). Black screen 22.2 s, 14.1 fps from 45 to 70 s after the load began, level with the control.
- **Counted:** yes
