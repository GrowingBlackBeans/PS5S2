# Batch L4S: lane 4's singles, read (night of 30 Nov - 1 Dec 2026)

Alpha T186 01.219.028, base PS5 13.60, handheld 1x, warm field route c4fada64155f, on the runner (PR 38 at 31ace18)
with the whole cache restored before every start. Rules: `batch-l4s-rules/BATCH-L4S-RULES.md` (sha1 ba9379ddc3a7),
frozen 1 Dec 02:40 UTC, before start 1. Runs: `runs/GrowingBlackBeans/2026-11-30-runM1L4S-*` (44). The two mixes
these singles come from are read in `batch-l4-read-2026-11-30.md` (PR #54).

## In short
- 44 of 44 ran, all restored and warm, 0 in the fast state, no crash. 12 of 12 controls counted (one, C5, was
  cut during the close after every window: it counts, by L7 amendment 2).
- **Three units moved alone:**
  - **a, thread placement (PS5_PIN, PS5_PLACE):** field walk 17.7 v 19.0 fps (p 0.0005). All four arm starts were
    below every control, as in both mixes.
  - **d, JIT_DISPATCH_BITS:** seconds under 16 MiB 50 v 22 (p 0.0060).
  - **k, UP_STALE_TARGETS:** largest block at the black 1,014 v 1,192 MiB (p 0.0022). Removing it means render
    targets that were drawn over and idle for 10 frames aren't deleted. Its proof held: the `stale render targets
    deleted` line is absent in all four k starts and present in every other start.
- **Five were quiet alone:** b UP_OOT_POLL_BACKOFF, e UP_TC_SHORT_COLLECT, f UP_TC_OOM_SPARE_FRAMES,
  g MESA_SHADER_CACHE_MAX_SIZE, j RADV_PS5_DISK_CACHE_PUT_NEW.
- Nothing is adopted or removed: phase 4 explains the control.

## Per unit (each alone: 4 starts v 12 controls, two-sided permutation, moved at p < 0.01, floor 1/1820)
| Unit | Call | What moved, or the nearest number (arm v controls) |
|---|---|---|
| a PS5_PIN, PS5_PLACE | **moved** | field walk 17.35-17.97 v 18.66-19.63 fps (p 0.0005) |
| b UP_OOT_POLL_BACKOFF | quiet | all p > 0.3 |
| d JIT_DISPATCH_BITS | **moved** | s under 16 MiB 26-124 v 10-40 (p 0.0060); under the bar: at the black 817-1,171 v 1,062-1,304 MiB (p 0.020), load (p 0.037) |
| e UP_TC_SHORT_COLLECT | quiet | all p > 0.35 |
| f UP_TC_OOM_SPARE_FRAMES | quiet | under the bar: load 22.9-29.4 v 11.4-26.3 s (p 0.017), s under 16 MiB and worst after the black (p 0.044) |
| g MESA_SHADER_CACHE_MAX_SIZE | quiet | all p > 0.12 |
| j RADV_PS5_DISK_CACHE_PUT_NEW | quiet | all p > 0.1 |
| k UP_STALE_TARGETS | **moved** | at the black 971-1,113 v 1,062-1,304 MiB (p 0.0022); under the bar: load 19.2-47.6 v 11.4-26.3 s (p 0.017), s under 16 MiB (p 0.046) |

The numbers come from the same places as in L4/L4B's read: at the black is the last `RADV_PS5_MEMORY available_mib=`
in `stderr.log` before `EDEN_TEST wait_met line=92`; the other five are run.json fields (scorer 10).

## The mixes' moves, credited to the singles
| Mix group | Its move | Credited to |
|---|---|---|
| L4 r, L4B b | field walk | a, thread placement |
| L4 q | at the black | k |
| L4 q | refusals, worst after the black | **open**: its other unit, PIPELINE_MEMORY_GATE_*, was never run alone |
| L4 s | s under 16 MiB | d |
| L4 s | refusals, at the black, load | **open**: UP_KEEP_BOOT_PIPELINES / _FLOOR_MIB never run alone |
| L4B g | at the black | k |
| L4B g | load | **open**: no single explains it. Its partners alone: j quiet, k under the bar (p 0.017); the third, UP_SHADER_REMOVAL_REFRESH, can't act on this route (below). So j and k together, or chance |
| L4B d | at the black | **open**: UP_FIRST_START_LIST_WRITE, UP_DRIVER_CACHE_EVERY never run alone |
| L4B e | at the black | **open**: UP_IR_FREE_RUNTIME, UP_FRITCHII_WIDEAFF never run alone |

So of the nine units that moved in both mixes, three moved alone, five of the eight run alone didn't, and the ninth
(UP_SHADER_REMOVAL_REFRESH) wasn't run, because it can't act on this route: its line (`stages looked up again after
a removal that freed programs`) is in none of 101 field-route controls nor in an hour of play, so on or off it takes
the same early return (L7W's rules, 1 Dec). Its two mix moves (L4 r, L4B g) go to their partners: L4 r's to a. The quiet five's mix moves come either from a partner in the group or
from two units together. The open rows name the partners a next singles batch would have to run.

## Erratum to the rules
The rules give the 4 v 12 floor as about 0.0011. It is 1/1820, about 0.0005, as corrected for L4/L4B in PR #54.
The bar (p < 0.01) and the calls don't change.
