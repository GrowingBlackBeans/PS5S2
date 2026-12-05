# run1182-t1-exit-env-vmatrim

One start of a settings or memory kit: docked at 1x, on the steered exit route from the first area into the next area (or standing outside the house for the Faster CPU standing starts).

- **Kit:** exit-vma
- **Arm:** T1 (driver memory trim)
- **Build:** T122
- **store_at_boot:** no store line in the log
- **ending:** script_end, 222 s
- **script:** see script.txt
- **available_vram_gib:** 6.00
- **Route:** the steered exit route from the first area: a walk, a talk scene, a dark stretch, the area change, then about 35 s in the next area
- **Date:** 2026-11-11
- **Result:** Ended at the script end after 222 s; crossed. Area-change low 32 MiB; slack median 303 MiB, but 15 over-budget images and five 'out of device memory, keeping more free' warnings at the first load, with the trim freeing and retaking about the same amount. No fps cost.
- **Counted:** yes
