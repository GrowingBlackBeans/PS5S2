# run2480-sr-k1-load

Indoor talk-route starts (23-25 Nov): the field, the big load into the town, a door, inside a building, the walk up to a person and the talk. Kits n3, n2r, np, t217 and sr.

- **Kit:** sr
- **Arm:** K1 (control)
- **Build:** T217
- **store_at_boot:** prep_c7869791 reused (78758)
- **ending:** crash, 491 s
- **script:** route-sr-crawl.txt
- **available_vram_gib:** 6.00
- **Route:** crawl route with the door fix
- **Date:** 2026-11-25
- **Result:** got indoors (door fix), froze about 28 s after the indoors check and crashed about 30 s later: SIGSEGV in generated code on a guest CPU thread. 776 rejected draws, all the 0x26b0 program; shadow pair 2.00 a frame.
- **Counted:** yes
