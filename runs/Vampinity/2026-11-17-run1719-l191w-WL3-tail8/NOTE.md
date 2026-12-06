# run1719-l191w-WL3-tail8

One start of the T191 tests of 16 and 17 Nov (handheld, 1x, same save and shader store).

- **Kit:** t191-wait
- **Arm:** WL (CH with the wait limit 30 s; EDEN_UP_GUEST_WRITE_WAIT_MS=30000)
- **Build:** T191
- **store_at_boot:** prep_5093ab9e reused (78735)
- **ending:** crash, 332 s
- **script:** route-load-tail8.txt
- **available_vram_gib:** 6.00
- **Route:** the load route with the stay after the load lengthened to 8 minutes
- **Date:** 2026-11-17
- **Result:** Sitting 2. Crashed after 332 s on the drawing thread: the app stopped itself after a graphics allocation was refused (out of device memory). No lost wait and no last try; longest memory wait 7184 ms. A different kind of crash from the wait-limit one.
- **Counted:** yes
