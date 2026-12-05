# run1537-loadwinb185-CB2-close10

One start of the T185 kits of 14 Nov (handheld, 1x): a load-window arm, a frame-ahead on or off arm, a frame-wait cap or a chip-wait counter arm.

- **Kit:** loadwin-b
- **Arm:** CB (RLOB with the window closing after 10 quiet s: EDEN_UP_GPU_READ_THROUGH_LOADS_CLOSE_S=10)
- **Build:** T185
- **store_at_boot:** prep_5093ab9e reused (78723)
- **ending:** script_end, 517 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** the route from the field to the area past the field, without the stand
- **Date:** 2026-11-14
- **Result:** Got through, graphics thread never waited, longest wait 1.4 s, black screen 18.2 s, 13.8 fps from 45 to 70 s after the load began. The only start of the batch that meets every line including the strict ones.
- **Counted:** yes
