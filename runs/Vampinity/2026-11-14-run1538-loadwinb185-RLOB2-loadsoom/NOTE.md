# run1538-loadwinb185-RLOB2-loadsoom

One start of the T185 kits of 14 Nov (handheld, 1x): a load-window arm, a frame-ahead on or off arm, a frame-wait cap or a chip-wait counter arm.

- **Kit:** loadwin-b
- **Arm:** RLOB (read-through only inside a load window, driver reserve and retry, frame ahead off, window closes after 30 quiet s)
- **Build:** T185
- **store_at_boot:** prep_5093ab9e reused (78723)
- **ending:** script_end, 496 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** the route from the field to the area past the field, without the stand
- **Date:** 2026-11-14
- **Result:** Got through, graphics thread never waited. Black screen 21.5 s. 11.4 fps from 45 to 70 s after the load began (control 13.9), 14.0 afterwards.
- **Counted:** yes
