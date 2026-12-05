# VMA_TRIM — what it does, and the 2 Dec result

*5 Dec 2026. Every number is from our 2 Dec desk read of the field-load kit's logs (runs in the 30 Nov-3 Dec runs pull
request). No judgement on play settings. This closes the "I'll post what it does" note from
discussion 7.*

## What it does

`EDEN_UP_VMA_TRIM=1` is a memory-slack lever. The emulator takes GPU memory for images from the driver in blocks (16 MiB
by default; 8 MiB in these runs, which set `EDEN_VMA_BLOCK_MIB=8`), and those blocks collect holes: memory that is
mapped but unused (420-495 MiB at the field load). While the pool is short or an area loads, VMA_TRIM makes a new image
use an existing hole instead of taking a new block. On T191 it is a runtime lever only; it does not change the shader store stamp.

## What was run

The field-load kit, 2 Dec 2026, six starts alternating control and VMA_TRIM: **c1 a1 c2 a2 c3 a3 = run2518-2523**,
on T191 + v4.0b (+ `EDEN_UP_GPU_PASS_TIME=1` for logging on every start). Arm **A** = control + `EDEN_UP_VMA_TRIM=1`
(run2519, 2521, 2523); arm **C** = control (run2518, 2520, 2522). Run on a copy of the owner's caches, docked, the
field-load route, ~300 s each. Logs only.

## Result: no lead

VMA_TRIM did not pass the kit's 3-against-3 rule on any measure in the load; the A and C ranges overlap. Per start, in the load window:

| run | arm | "out of device memory" lines | frames over 100 ms (kit) |
|---|---|---|---|
| run2519 | A (VMA_TRIM) | 27 | 75 |
| run2521 | A (VMA_TRIM) | 21 | 60 |
| run2523 | A (VMA_TRIM) | 42 | 84 |
| run2518 | C (control) | 31 | 78 |
| run2520 | C (control) | 41 | 101 |
| run2522 | C (control) | 38 | 98+ |

The A-arm counts (21-42) overlap the control counts (31-41); by refusal lines, the two best starts and the worst start are
all in the A arm (by frames over 100 ms, the worst is a control), so the lever does not track with the result. Free memory at the black (902-1050 MiB across the six) tracked the
slow frames the wrong way round (r +0.81: more free, more slow frames), about as strongly as the refusal count (r 0.88).

The read's lead for what the load is bound by is the texture cache hitting "out of device memory" over and
over and the back thread churning on image creates/uploads/deletes — not the VMA slack.

## Caveats

n = 6, desk read of the logs. The read's own correction notes the memory reading is not settled: free-memory-at-black
and the refusal count both correlate with slow frames and, with only six runs, cannot be told apart. So this is "no
lead for VMA_TRIM in the field load," not a proof that the slack never matters.
