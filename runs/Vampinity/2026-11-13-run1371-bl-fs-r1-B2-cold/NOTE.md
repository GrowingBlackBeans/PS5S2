# run1371-bl-fs-r1-B2-cold

One start from the first-start rounds: cold means empty caches, warm means the caches the earlier start of the batch left, on the settings named in the arm.

- **Kit:** boot-fs
- **Arm:** B2 cold store (control + EDEN_UP_SHADER_PREP_SOURCE_STAMP=1, EDEN_UP_SHADER_PREP_SKIP_RUNTIME=1, EDEN_UP_MESH_CACHE=1, EDEN_UP_FAST_TRANSLATE=1, EDEN_UP_EVICT_KEEP_SSBO=1)
- **Build:** untagged (13 Nov build c)
- **store_at_boot:** prep_727927a9 new (0)
- **ending:** script_end, 548 s
- **script:** zelda-first-start-watch-wait-30s.v6.txt
- **available_vram_gib:** 6.00
- **Route:** New Game, the whole opening watched, out of the house door, then a stand outside
- **Date:** 2026-11-13
- **Result:** Script end at 548 s. These switches move the shader-store stamp, so this start ran on an empty store of its own while the controls were warm; it only fills B2's store.
- **Counted:** no (cold shader store against warm controls: the plan's own read says this start is a warm-up, not a data point)
