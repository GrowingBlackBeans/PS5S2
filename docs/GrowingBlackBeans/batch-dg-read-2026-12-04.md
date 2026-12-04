# Batch DG: D's guest-write wait (G) on the clean seed, read (4 Dec 2026)

Alpha T186 01.219.028, base PS5 13.60, handheld 1x, warm field route c4fada64155f, on the runner (PR 38 at 31ace18).
Every start booted the clean seed (copy cs1: the shader store kept, no driver pipeline cache), restored before every
start. Rules: `batch-dg-rules/BATCH-DG-RULES.md` (sha1 e77a8ba06aab), amendments 1-3 beside it. Runs:
`runs/GrowingBlackBeans/2026-12-03-runM1DG-*` (19): 15 controls and 4 starts of g (`EDEN_UP_GUEST_WRITE_WAIT_MS=10000`
taken out, so a guest write waits the 2 s default for a memory block, as in D's G).

## In short
- 19 of 19 ran. All booted cs1, none in the fast state, no hang. **3 controls crashed** (below), leaving **12 eligible
  controls**. The rules need 10.
- **The call: not repeated here.** Waits over 2 s were seen, and g's load didn't get shorter (p 0.61). D's G (all four
  g loads below all twelve controls) didn't happen on our console.
- **But the batch barely exercised the mechanism** (review): only C12 went past 2 s (2,013 and 2,094 ms), and g's four
  starts had one fault wait between them (G2, 4 ms). The cap could have saved about 0.1 s in one control, against the
  ~20 s the rules expected. "Not repeated here" stands as the frozen call. It means the clean seed on our console
  rarely makes the waits G shortens, not that G doesn't work.
- **Named, not a move:** graphics refusals, g higher (median 8 against 2), p 0.029. That's above the bar of 0.01. The
  rules expected D's refusal lead might show again and couldn't pass the bar at these counts.
- Nothing is adopted or removed: phase 4 explains the control.

## Sittings
Three sittings (amendments 1 and 3): starts 1-2 on 3 Dec; 4-16, then 3, the night of 3-4 Dec; 17-19, three control
reruns, on 4 Dec. The sitting check compares eligible controls on the six numbers. Sitting 3 against 1+2 (3 against
9, the only comparison whose smallest possible p is under 0.01): lowest p 0.35. Sitting 2 against 3 and 1 against 2
can't reach 0.01 at their sizes and show nothing either. The pooled read stands.

## The six numbers (4 g starts v 12 eligible controls, two-sided permutation, moved at p < 0.01)
| Number | g (4) | Controls (12) | p |
|---|---|---|---|
| load, s | 160.6-171.6 (median 166.3) | 154.9-178.0 (median 163.6) | 0.61 |
| graphics refusals to script_end | 0-11 (median 8) | 0-7 (median 2) | 0.029 |
| largest block at the black, MiB | 630-923 | 448-1,044 | 0.98 |
| seconds under 16 MiB | 22-36 | 18-46 | 0.57 |
| worst frame after the black, ms | 28,960-32,359 | 23,336-36,551 | 0.90 |
| field walk, fps | 12.76-13.72 | 12.24-13.98 | 0.49 |

Distinct failed image shapes, beside the tries: 0-4 v 0-4 (p 0.53). Loads, sorted: C C C C g C C C C g g C C g C C.

## Fault waits per start (the rules, l.82-83)
| Start | Fault waits | Longest | Over 2,000 ms | Outcome |
|---|---|---|---|---|
| C1 | 2 | 77 ms | 0 | got a block |
| C5 | 1 | 2 ms | 0 | got a block |
| G2 | 1 | 4 ms | 0 | got a block |
| C6 | 1 | 84 ms | 0 | got a block |
| C8 | 1 | 22 ms | 0 | got a block |
| C9 | 1 | 2 ms | 0 | got a block |
| C10 | 1 | 203 ms | 0 | got a block |
| C11 | 1 | 3 ms | 0 | got a block |
| **C12** | **9** | **2,094 ms** | **2** | got a block |
| C13 | 1 | 3 ms | 0 | got a block |
| C14 | 2 | 82 ms | 0 | got a block |
| all others | 0 | | | |

The rules also ask whether the loads split like D's (~142 and ~166 s). They don't: ours run continuously from 154.9 to
178.0 s.

## The crashes
Three controls (starts 3, 5 and 11, all in the second sitting) crashed 377-398 s into the start, during the clean
seed's long load after the gate. Each was a SIGSEGV at address 0x0000001004000020, at the same code location outside the
app's code (0x00000008000b8766), twice on VkPipelineBuilder and once on GPUBack. The largest free block was 9-22 MiB.
No g start crashed: 3 of 15 against 0 of 4 is chance by itself. The three reruns (17-19) didn't crash. Their NOTE.md
files carry the runner's crash record.

The crashed controls' (C2, C4, C9) `NOTE.md` files carry the runner's crash record: the address, thread and time. Their
`run.json` reads `crash_class: none / no_crash_evidence` because the console's crash reports weren't packed, so the
scorer had none to read. The address can't be checked from the packed logs themselves, only from the notes (review).

## Packing note
Each `run.json` reads `control_eligible: false`. The packer's eligibility check expects a warm boot with driver-cache
records, and the clean seed has none, by design. Eligibility here is the rules': a control that completed the script
from the cs1 boot with settings as written.

## Against what we expected (written before start 1)
- "Loads much longer than our warm route's, near D's two and a half minutes." Yes: 155-178 s against about 20 s warm.
- "Whether any wait passes 2 s is the open question." Two did, in one control (C12). That's enough to rule out
  "didn't act here", but too little for a difference to show (above).
- "If it repeats, a load shorter by about 20 s." It didn't. g's median is 3 s longer.

## What this can and can't see
It speaks for the clean seed's load on this route, handheld, through the field walk. A false move on one of the six
numbers is expected in about 3-4% of arms. It can't see docked play, another firmware or the picture.

## Notes (review)
- Starts 17-19 are packed under 3 Dec, the batch's date, but ran on 4 Dec.
- The p values are the frozen rules' two-sided permutation test on means. The table shows ranges and medians.

