# run2357-t208-b-i2-I2-load

First kits of the T208 and T209 builds (23 Nov) on the standard route, plus T208's indoor part B.

- **Kit:** t208
- **Arm:** I2 (control, part B indoors)
- **Build:** T208
- **store_at_boot:** prep_c7869791 reused (73762)
- **ending:** crash, 850 s
- **script:** route-t208-indoor.txt
- **available_vram_gib:** 6.00
- **Route:** indoor route (T208 part B): field, big load, town, a door and a stand inside
- **Date:** 2026-11-23
- **Result:** slow inside (11.3 fps, frames up to 20.5 s, 3 Hang watch events), then a crash at 850 s: SIGSEGV on CPUCore_4 in generated code, largest free block 2 MiB (class G, a game-side crash).
- **Counted:** yes
