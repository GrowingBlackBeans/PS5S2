# run2328-n2-t2-T2-load

Two route kits on T191 with play settings v4.0b, docked (22 Nov): N2, the indoor talk (E without and T with the talk presses), and N5, the second big load (out of the town and back in).

- **Kit:** n2
- **Arm:** T2 (talk presses)
- **Build:** T191
- **store_at_boot:** prep_5093ab9e reused (78740)
- **ending:** crash, 504 s
- **script:** route-n2-t.txt
- **available_vram_gib:** 6.00
- **Route:** indoor talk route, T variant: field, big load, town, a door, inside, the walk up to a person, the talk presses, a 300 s stand
- **Date:** 2026-11-22
- **Result:** indoors; free memory in one piece ran out 25 s before the Talk mark; under 1 fps after it, then a crash at app 504 s: VK_ERROR_OUT_OF_DEVICE_MEMORY on GPUBack, the test script's 8,294,400 byte picture buffer named (class B, the test tool's end).
- **Counted:** yes
