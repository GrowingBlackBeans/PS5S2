# run1696-l191w-WL3-tail8

One start of the T191 tests of 16 and 17 Nov (handheld, 1x, same save and shader store).

- **Kit:** t191-wait
- **Arm:** WL (CH with the wait limit 30 s; EDEN_UP_GUEST_WRITE_WAIT_MS=30000)
- **Build:** T191
- **store_at_boot:** prep_5093ab9e reused (78735)
- **ending:** script_end, 718 s
- **script:** route-load-tail8.txt
- **available_vram_gib:** 6.00
- **Route:** the load route with the stay after the load lengthened to 8 minutes
- **Date:** 2026-11-16
- **Result:** Sitting 1. Ran to script end (718 s), 13.9 fps in the last minute. One memory wait of 18817 ms (past the old 10 s limit) ended with a block; 5 hang reports. A 10 s limit would have cut that wait off.
- **Counted:** yes
