# run1551-loadwinb2185-RB1-control

One start of the 14 Nov T185 reading kits (the last two are T186): the arm and result are in the line below.

- **Kit:** t185-loadwin-b2
- **Arm:** RB1 (control): the frame-ahead-off base, no load window
- **Build:** T185
- **store_at_boot:** prep_5093ab9e reused (78723)
- **ending:** crash, 221 s
- **script:** route-field-to-past-field.works-run1397.txt
- **available_vram_gib:** 6.00
- **Route:** the standard route: the field walk to the gate, the big load, then standing and a short walk in the area past the field
- **Date:** 2026-11-14
- **Result:** Crashed 221 s after the app started, 17 s into the black of the big load: the driver ran out of memory while finishing a command buffer (VK_ERROR_OUT_OF_DEVICE_MEMORY). No memory wait had been logged before it.
- **Counted:** yes
