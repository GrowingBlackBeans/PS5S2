# run1509-loadwin185-RL1-loads

One start of the T185 kits of 14 Nov (handheld, 1x): a load-window arm, a frame-ahead on or off arm, a frame-wait cap or a chip-wait counter arm.

- **Kit:** loadwin
- **Arm:** RL (read-through only inside a load window: EDEN_UP_GPU_READ_THROUGH_LOADS=1, window closes after 30 quiet s)
- **Build:** T185
- **store_at_boot:** prep_5093ab9e reused (78723)
- **ending:** script_end, 525 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** the route from the field to the area past the field, without the stand
- **Date:** 2026-11-14
- **Result:** Got through, graphics thread never waited. Black screen 26.5 s. From 45 to 70 s after the load began only 9.5 fps (control 14.3); the window opened three times (one stayed open about 50 to 58 s), and 3 five-second blocks had a frame over 250 ms (worst 806 ms). 14.1 fps afterwards.
- **Counted:** yes
