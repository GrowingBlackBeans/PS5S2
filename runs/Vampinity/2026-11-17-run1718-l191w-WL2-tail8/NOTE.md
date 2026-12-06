# run1718-l191w-WL2-tail8

One start of the T191 tests of 16 and 17 Nov (handheld, 1x, same save and shader store).

- **Kit:** t191-wait
- **Arm:** WL (CH with the wait limit 30 s; EDEN_UP_GUEST_WRITE_WAIT_MS=30000)
- **Build:** T191
- **store_at_boot:** prep_5093ab9e reused (78735)
- **ending:** script_end, 694 s
- **script:** route-load-tail8.txt
- **available_vram_gib:** 6.00
- **Route:** the load route with the stay after the load lengthened to 8 minutes
- **Date:** 2026-11-17
- **Result:** Sitting 2. Ran to script end (694 s) but did not come back: 0.2 fps in the last minute. At least 5 memory waits past 10 s (12.3 to 14.0 s) all ended with a block; 5 hang reports. The longer waits ended, but the game was not playable after them.
- **Counted:** yes
