# Batches L4 and L4B: lane 4's two mixes, read together (29-30 Nov 2026)

Alpha T186 01.219.028, base PS5 13.60, handheld 1x, warm field route c4fada64155f, on the runner (PR 38 at 31ace18)
with the whole cache restored before every start. Rules: `batch-l4-rules/BATCH-L4-RULES.md` (sha1 933454efc152) and
`batch-l4b-rules/BATCH-L4B-RULES.md` (sha1 5c3bd38d129e), both frozen before their first start. Runs:
`runs/GrowingBlackBeans/2026-11-29-runM1L4-*` (40) and `2026-11-30-runM1L4B-*` (44).

## In short
- 84 of 84 ran, all restored and warm, 0 in the fast state, no crash. 12 of 12 controls counted in each mix.
- **Thread placement moved in both mixes:** r in L4 -1.3 fps (17.79 v 19.06), b in L4B about -1.4 fps
  (17.41-17.81 v 18.71-19.44, p 0.0005). Each time, all four arm starts were below every control.
- **v settled in L4:** the unpacked-file cache cap at 32 MiB saves about 200 MiB at the black (1,008 v 1,216).
- **9 units moved in both mixes** and go to singles next, 9 moved in one with the move explained, and 5 were removed
  twice with no harm seen.
- **h (DYNAMIC_FPS off) is a hold:** in all four starts the field walk's steering stalled at its first point
  (`steer_timeout line=57`, the player seen on the minimap 4 times in 299 looks). The game kept running at about
  18 fps. With h, this route can't measure the walk.
- **j (TRANSCODE_WAIT off):** quiet, removed, no harm seen.
- Nothing is adopted or removed: phase 4 explains the control.

## Per group (two-sided permutation, moved at p < 0.01)
| Mix | Group | Call | What moved (arm v controls) |
|---|---|---|---|
| L4 | p | quiet | refusals 8.5 v 2 (p 0.025, under the bar) |
| L4 | q | moved | refusals 28.5 v 2 (p 0.0005); at the black 1,093 v 1,216 MiB (p 0.0038); worst after the black 5.2 v 1.3 s (p 0.0016) |
| L4 | r | moved | field walk 17.79 v 19.06 fps (p 0.0005) |
| L4 | s | moved | refusals 23.5 v 2 (p 0.0049); at the black 1,105 v 1,216 (p 0.0016); s under 16 MiB 44 v 23 (p 0.0055); load 25.8 v 19.8 s (p 0.0005) |
| L4 | t, u | quiet | nothing near the bar |
| L4 | v | moved (one unit) | at the black 1,008 v 1,216 MiB (p 0.0005); refusals 16 v 2 (p 0.0005) |
| L4B | a | quiet | all p > 0.2 |
| L4B | b | moved | field walk 17.41-17.81 v 18.71-19.44 fps (p 0.0005) |
| L4B | d | moved | at the black 994-1,137 v 1,031-1,291 MiB (p 0.0044) |
| L4B | e | moved | at the black 1,016-1,181 v 1,031-1,291 MiB (p 0.0093) |
| L4B | f | quiet | all p > 0.4 |
| L4B | g | moved | at the black 989-1,173 v 1,031-1,291 MiB (p 0.0088); load 25-256 v 11-33 s (p 0.0060); G3 is the extreme (524 refusals, 256 s load) |
| L4B | h | hold | 0 of 4 starts count: the route stalled at the field walk's first point |
| L4B | j | quiet | all p > 0.6 |

Where each number comes from, per start, so anyone can check it the same way:
- **at the black (MiB):** not a run.json field. It is the `available_mib=` value of the last `RADV_PS5_MEMORY` line in
  `stderr.log` before the route's `EDEN_TEST wait_met line=92`, in log order (the rule since 21 Nov; for a crashed
  start, the crash copy's stderr). `eglog/memfree.py show RUN` prints the same figure first, as "at the black".
- **refusals, s under 16 MiB, worst after the black, load, field walk:** run.json's `graphics_refusals`,
  `seconds_under_16_mib`, `worst_after_black_ms`, `load_s` and `win_field_walk_fps` (scorer 10).

## The two-mix call, per unit
| Unit | L4 | L4B | Call |
|---|---|---|---|
| PS5_PIN, PS5_PLACE | r | b | **moved in both** |
| UP_OOT_POLL_BACKOFF | q | b | **moved in both** (memory in L4, fps in L4B) |
| JIT_DISPATCH_BITS | s | d | **moved in both** |
| UP_TC_SHORT_COLLECT | r | d | **moved in both** (fps in L4, memory in L4B) |
| UP_TC_OOM_SPARE_FRAMES | s | e | **moved in both** |
| MESA_SHADER_CACHE_MAX_SIZE | q | e | **moved in both** |
| UP_SHADER_REMOVAL_REFRESH | r | g | **moved in both** (fps in L4, memory and load in L4B) |
| RADV_PS5_DISK_CACHE_PUT_NEW | s | g | **moved in both** |
| UP_STALE_TARGETS | q | g | **moved in both** |
| PIPELINE_MEMORY_GATE_* | q | a | moved in one, explained |
| UP_PREP_UNREAD_HANDLE | p | b | moved in one, explained |
| RADV_PS5_DISK_CACHE_DRAIN_EXIT | u | b | moved in one, explained |
| UP_FIRST_START_LIST_WRITE | t | d | moved in one, explained |
| UP_DRIVER_CACHE_EVERY | p | d | moved in one, explained |
| UP_IR_FREE_RUNTIME | u | e | moved in one, explained |
| UP_FRITCHII_WIDEAFF | t | e | moved in one, explained |
| UP_KEEP_BOOT_PIPELINES, _FLOOR_MIB | s | f | moved in one, explained |
| RADV_PS5_DISK_CACHE_SKIP_KNOWN | r | f | moved in one, explained |
| RADV_PS5_DISK_CACHE_ZLIB_LEVEL | t | a | removed, no harm seen |
| NX2_RADV_MESH_COMPUTE_LATE_DEREFS | u | a | removed, no harm seen |
| UP_AREA_BUDGET | p | a | removed, no harm seen |
| UP_OOT_FAST_LOOKUP | p | f | removed, no harm seen |
| JIT_CACHE_MIB | u | f | removed, no harm seen |

"Explained" is the rule's: a unit that moved in one mix is taken out alone only if no unit of that moved group
moved in both, and every moved group here has one.

## How far to trust it
- Identical controls give a false move in about 3-4% of arms. L4B moved in four of six groups, and three of them
  (d, e, g) on the same number, with ranges overlapping the controls' and p values of 0.004-0.009. The floor for
  4 v 12 is 1/1820, about 0.0005 (the value r and b hit), so these sit 8 to 17 times above it. Read them as leads
  for the singles, not findings. (Corrected 1 Dec: this said the floor was 0.0011. Thanks, Vampinity.)
- Placement is the clean result: two mixes, eight of eight arm starts below every control.
- The design gives nine singles, more than planned. Next: rules for nine single-unit arms plus L7's w split, frozen
  before the first start, about two nights. h needs a measure that survives the fixed frame step.
- All of this is for the gate load on this route, handheld, from a fresh start. It doesn't cover long play, docked,
  another firmware, or the picture.
