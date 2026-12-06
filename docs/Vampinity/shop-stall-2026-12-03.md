# The town-shop stall, and the lever that fixes it: EDEN_UP_L1868_PADDED_SQUARE (3 Dec 2026)

Desk read of the town-shop stall and the A/B that pins it to one switch. Builds: the symptom and cause were read on
**T217** (run2482), **T221p** (run2524, run2530) and **T191b** (run2531); the A/B ran on **T221p** (sq kit, 6 starts);
the switch went live in Vampinity's play build **T191bsq** with play settings v4.0c (3 Dec) and is still on in **T191bsqW** with v4.0d (since 4 Dec). Base PS5, 13.60, docked. Summary rows
only — no raw logs.

## In short
- **Symptom:** walking into a shop in a later area, the picture
  drops to **1-2 fps for 50-110 s**. It starts **during the move deeper into the shop, not at entry** — a few seconds
  into the forward walk toward the counter. Usually it comes back on its own; at worst (**T191b run2531, switch off**) it
  stalled and then **crashed out of memory** (`VK_ERROR_OUT_OF_DEVICE_MEMORY`, largest free block down to ~1 MiB). Seen
  on T217, T221p and T191b.
- **Cause:** the shop's own render targets fill the 12,352 MiB pool. Images grow ~1.0-1.4 GiB in 2-8 s, almost all
  render targets; the largest free block sits at **0-2 MiB for 30-80 s**. About 160 small/medium targets a run are
  refused — roughly a third are Ocarina's resized shadow-map **depth** targets (odd-size squares plus their GOB-padded
  twins), the rest 1280x720 / 2560x1440 frame targets. It *lasts* because the collectors age targets by frames
  ("unused for 10 frames"): in the stall one frame takes seconds, so old targets are never aged out, while the game's
  CPU waits up to 12 s for a 2 MiB block and the reclaim pass can't run (the GPU thread is stuck in the refused-target
  path). The 12288x12288 D16 (288 MiB: 12288 × 12288 × 2 bytes, as the big-image log says) is held through the whole shop in every run (~1/4 of the rise).
- **The lever:** `EDEN_UP_L1868_PADDED_SQUARE` (Lichii #1868, "padded depth square"). It pads the odd-size depth square
  targets so the pool can reuse them instead of fragmenting on them. With it on, the collector keeps up and the fresh
  targets get placed.
- **Result:** in a 6-start A/B on T221p, the control (switch off) stalled **3 of 3**, the arm (switch on) **0 of 3**.
  A same-input check puts the memory failures on the switch, not on what Link happened to do. It is **live since v4.0c** (T191bsq), and still on in v4.0d (T191bsqW).

## The A/B — sq kit, T221p, 6 starts (C A C A C A) on a copy of the caches
**C = control (switch off), P = arm (`EDEN_UP_L1868_PADDED_SQUARE` on).** Same build, same route, same env; the only
difference is the switch.

| | C1 | C2 | C3 | P1 | P2 | P3 |
|---|---|---|---|---|---|---|
| stalled? | yes | yes | yes | no | no | no |
| images refused | 143 | 154 | 162 | 1 | 2 | 0 |
| "render target without memory" | 64x | 64x | 64x | 1 | 1 | 0 |
| worst frame, ms | 6,756 | 14,536 | 8,105 | 900 | 928 | 922 |
| images held at the shop, MiB | 2,835 | 2,801 | 2,726 | 2,323 | 2,443 | not logged* |

\* P3's run report has no images figure in its Held line (only jit and tables), so there is no number to give.

Both arms run the pool to 0-2 MiB largest free; the difference is whether the fresh targets can be *placed*. With the
depth squares padded (P) the collector recycles hard and refuses ~nothing; without it (C) the pool fragments on the
odd-size squares and the shop's target burst can't be satisfied — 143-162 refusals, 50 s under 5 fps.

## Same-input check — the confound is gone for the stall's start
In sq both arms have byte-identical inputs and views from the room load up to C's first freeze (**1.7 / 5.7 / 3.8 s
after the room's load-black**, during the forward walk). Counting the memory failures per run over the **same window in
both arms: entry → entry + 6 s** (it brackets C's freeze; P never freezes, so P's counts use the same 6 s, pair by pair):

| window (entry -> entry + 6 s) | C1 | C2 | C3 | P1 | P2 | P3 |
|---|---|---|---|---|---|---|
| render target without memory | 2 | 3 | 1 | 0 | 0 | 0 |
| image left without memory (unbacked) | 4 | 5 | 3 | 0 | 0 | 0 |

Outside the window, over the whole run (stderr has no timestamps), CreateBuffer out-of-memory: C 15 / 3 / 23, P 0 / 0 / 0.

**C fails in all 3, P in none** — with the same inputs. So the failures are the switch's doing, not the player's path.

## The fixed-view test — inconclusive, and it tells us why
A follow-up kit (fv, T221p) had both arms stand still with the camera Z-locked for ~90 s, to remove the walk. **Neither
arm stalled (C 0/3).** That is not evidence the lever is unneeded — the **static stand does not reproduce the trigger**.
The stall needs the *walk deeper into the shop*, where fresh geometry streams new targets; standing asks the pool for
nothing new. So fv is inconclusive for the lever and confirms the trigger is the in-shop movement, not the view.

## The pause check — no stutter from the switch
A frame-diff metric flagged more runs of identical frames in the switch-on stands than switch-off, which looked like
pauses. It is a metric artefact of a near-static scene: the present cadence is steady (~24 fps, worst frame < 85 ms) in
both arms, no hold reaches 1.5 s, the on-screen animation keeps moving through every flagged "freeze", and the counts
vanish the moment the scene is walking. The switch adds no stutter.

## Where it stands
`EDEN_UP_L1868_PADDED_SQUARE` is **on in Vampinity's play settings since v4.0c** (T191bsq; still on in v4.0d, T191bsqW). The deeper fixes the cause
suggests — aging the collectors by time as well as frames so a stalled frame still frees targets, and not holding the
12288 D16 through the shop — are separate and not done here.

*Read from: the shop-stall source read (T217/T221p, 3 Dec), the sq A/B read files (T221p, 6 starts), the fixed-view
read, the trigger and pause write-ups, and the switch ledger (#1868 = padded depth square). Per-run summary rows only.*
