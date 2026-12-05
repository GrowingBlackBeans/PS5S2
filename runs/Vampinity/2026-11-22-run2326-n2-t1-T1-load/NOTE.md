# run2326-n2-t1-T1-load

Two route kits on T191 with play settings v4.0b, docked (22 Nov): N2, the indoor talk (E without and T with the talk presses), and N5, the second big load (out of the town and back in).

- **Kit:** n2
- **Arm:** T1 (talk presses)
- **Build:** T191
- **store_at_boot:** prep_5093ab9e reused (78740)
- **ending:** crash, 527 s
- **script:** route-n2-t.txt
- **available_vram_gib:** 6.00
- **Route:** indoor talk route, T variant: field, big load, town, a door, inside, the walk up to a person, the talk presses, a 300 s stand
- **Date:** 2026-11-22
- **Result:** indoors, all 5 presses made; under 1 fps after the presses, never came back in 46 s, then a crash at app 527 s: SIGSEGV on CPUCore_2 in generated code (a read of a swapped-out guest page), about a second after five game threads lost their memory waits, 2 MiB free (class G, the game).
- **Counted:** yes
