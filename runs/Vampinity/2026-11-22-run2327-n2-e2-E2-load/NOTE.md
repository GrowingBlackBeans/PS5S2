# run2327-n2-e2-E2-load

Two route kits on T191 with play settings v4.0b, docked (22 Nov): N2, the indoor talk (E without and T with the talk presses), and N5, the second big load (out of the town and back in).

- **Kit:** n2
- **Arm:** E2 (no talk press)
- **Build:** T191
- **store_at_boot:** prep_5093ab9e reused (78740)
- **ending:** crash, 545 s
- **script:** route-n2-e.txt
- **available_vram_gib:** 6.00
- **Route:** indoor talk route, E variant: field, big load, town, a door, inside, the walk up to a person, no talk press, a 300 s stand
- **Date:** 2026-11-22
- **Result:** indoors; the crawl began before the Talk mark and came back to 11 to 25 fps about 10 s after it for about 50 s, then a crash at app 545 s: VK_ERROR_OUT_OF_DEVICE_MEMORY on GPUBack with the test script's dialogue look open (class B, very likely; the size of the last request was not logged).
- **Counted:** yes
