# run1511-loadwin185-RT1-readthrough

One start of the T185 kits of 14 Nov (handheld, 1x): a load-window arm, a frame-ahead on or off arm, a frame-wait cap or a chip-wait counter arm.

- **Kit:** loadwin
- **Arm:** RT (read-through always on: EDEN_UP_GPU_READ_THROUGH=2, EDEN_UP_FAULT_RESERVE=1, EDEN_UP_FAULT_LAST_TRY=1)
- **Build:** T185
- **store_at_boot:** prep_5093ab9e reused (78723)
- **ending:** script_end, 495 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** the route from the field to the area past the field, without the stand
- **Date:** 2026-11-14
- **Result:** Got through, graphics thread never waited. Black screen 20.4 s. 11.4 fps through the whole stay, about 3 under the control.
- **Counted:** yes
