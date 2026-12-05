# run2531-t191sr-r0-load

Town-shop starts: the long shop walk (sr) into the town shop, where some builds stall.

- **Kit:** t191sr
- **Arm:** one start
- **Build:** T191b-credit
- **store_at_boot:** prep_5093ab9e reused (78695)
- **Route:** route-sr-crawl.r0c.txt (sr with the door ladder)
- **Date:** 2026-12-03
- **Result:** stall then crash: in the shop the 5 s lines fell under 5 fps from app ~471 (0.3-2.9 fps, worst frame 8,638 ms), then VK_ERROR_OUT_OF_DEVICE_MEMORY on GPUBack at app ~499.
- **Counted:** yes
