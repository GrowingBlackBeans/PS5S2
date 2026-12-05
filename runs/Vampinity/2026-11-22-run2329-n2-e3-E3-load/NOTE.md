# run2329-n2-e3-E3-load

Two route kits on T191 with play settings v4.0b, docked (22 Nov): N2, the indoor talk (E without and T with the talk presses), and N5, the second big load (out of the town and back in).

- **Kit:** n2
- **Arm:** E3 (no talk press)
- **Build:** T191
- **store_at_boot:** prep_5093ab9e reused (78740)
- **ending:** crash, 469 s
- **script:** route-n2-e.txt
- **available_vram_gib:** 6.00
- **Route:** indoor talk route, E variant: field, big load, town, a door, inside, the walk up to a person, no talk press, a 300 s stand
- **Date:** 2026-11-22
- **Result:** indoors; the crawl began before the Talk mark, then a crash 8 s after it at app 469 s: VK_ERROR_OUT_OF_DEVICE_MEMORY on GPUBack, the test script's 8,294,400 byte picture buffer named (class B, the test tool's end).
- **Counted:** yes
