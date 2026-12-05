# run1692-l191w-CH1-tail8

One start of the T191 tests of 16 and 17 Nov (handheld, 1x, same save and shader store).

- **Kit:** t191-wait
- **Arm:** CH (control: hog 384 + hitch log, wait limit 10 s; EDEN_TEST_POOL_HOG_MIB=384, EDEN_UP_HITCH_TRACE=1)
- **Build:** T191
- **store_at_boot:** prep_5093ab9e reused (78735)
- **ending:** crash, 298 s
- **script:** route-load-tail8.txt
- **available_vram_gib:** 6.00
- **Route:** the load route with the stay after the load lengthened to 8 minutes
- **Date:** 2026-11-16
- **Result:** Sitting 1. Crashed after 298 s on a game thread (CPUCore_2), soon after the load: a memory wait ran past 10 s (10059 ms), two last tries failed and the crash address lies in the memory piece of a failed one. Largest free block 0 MiB, 2 hang reports with the lock held by the copy-back thread. It did not come back.
- **Counted:** yes
