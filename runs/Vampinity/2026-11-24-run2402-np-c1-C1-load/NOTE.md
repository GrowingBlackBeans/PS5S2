# run2402-np-c1-C1-load

Indoor talk-route starts (23-25 Nov): the field, the big load into the town, a door, inside a building, the walk up to a person and the talk. Kits n3, n2r, np, t217 and sr.

- **Kit:** np
- **Arm:** C1 (control)
- **Build:** T209
- **store_at_boot:** prep_c7869791 reused (78757)
- **ending:** crash, 535 s
- **script:** route-np-t.txt
- **available_vram_gib:** 6.00
- **Route:** indoor talk route with the door re-look (N2's T route)
- **Date:** 2026-11-24
- **Result:** slow inside (first window under 5 fps at door +35, slowest 0.14 fps), then a crash at app 535 s (door +109): std::bad_alloc on CPUCore_2.
- **Counted:** yes
