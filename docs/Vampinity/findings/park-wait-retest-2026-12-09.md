# Park wait retest, pw9 (9 Dec): no ask

> **Base: OFF the control's base (MEASURING.md §1a).** Every start ran on T191bsqW (01.219.028, Dec 3 2026 20:18:17)
> with the v4.0d play env (the control env + 7 play lines), not on the alpha T186 + the control env. The numbers hold for
> that build only: this informs, but it can't close a roadmap item, settle a switch or count toward phase 4. Park wait is
> redone on the agreed base. See docs/Vampinity/BASE-CHECK-2026-12-10.md.

Runs 2704-2722. Docked, build T191bsqW on a test copy of the shader store. K = control; P = K + `EDEN_UP_L1639_PARK_WAIT=1`.
Follows the three park wait sittings pw8d, pw8e and pw8f/pw8g (#91, #96).

## What it was meant to test
The same K v P question as pw8d-g, with two changes asked for after them: a seeded mixed block order (P first in some
blocks, K first in others) instead of strict alternation, and a second route through a house door in Kokiri Forest (D,
the door load) next to the Hyrule Field walk (F). The rules were written down before the run: 8 F blocks and 6 D blocks, and an ask only on an F lead (all 8 pairs
P ahead, median at least +1 fps) together with a safe door load. Anything else means no ask: we don't propose the switch
for the play settings.

## What happened
- **The door route never proved.** Its proving start (K0D, one uncounted K start that must reach the door first) ended without reaching the door, so by the rules no door block
  ran. D is not judged. Why K0D missed the door is not known yet.
- **P1F crashed** in the town load (the app closed, at about 193 s). The kit's rules say a failed start ends the night.
  The driver did not stop: it only stops on a stall, freeze or stop, not on an app crash. That is a mismatch in our kit,
  not in the build. It ran 15 more starts. The console was handed back clean.
- So by the registered rules: **F not judged** (the stop comes inside the first block), **SAFETY: NOT SAFE** (a P start
  failed, no K start did), **D not judged**. **Outcome: no ask. Park wait stays out of the play settings.**

## Description only (the starts after the stop)
| | P | K |
|---|---|---|
| pw9, field fps median (full-time starts) | 20.4 (7) | 18.1 (8) |
| pooled pw8d + pw8e + pw8f/g + pw9 | 20.5 (25, 20.0-21.2) | 18.1 (26, 17.5-18.5) |
| failed starts in all counted park wait field starts | 1 of 26 | 0 of 26 |

- P was ahead in all 7 complete field pairs (+1.9 to +2.85 fps). Every pooled P start is above every pooled K start.
- **The cost is still there:** worst frame median P 1328 ms v K 753 ms. Junk only in P starts: P1F, a 0.1 s black dropout
  after the load; P5F, about 1 s of white blocky patches as the town fades in.
- Every still of every start was looked at by eye: no streaks or bands.

## Limits
One crash in 26 P starts can't give a crash rate, and 0 in 26 K starts can't show K never crashes. Every start reuses
the store's test copy (no cache reset). nexHEN v1.00 was loaded one-shot on the host (plugins.ini empty).

## Next
- Fix our test kit so the written rule and the driver stop on the same failures.
- Find out why K0D missed the door before any door read.
- Park wait gives about +2.3 to +2.6 fps on the field walk in every sitting (median v median), but comes with longer worst frames, junk in the town
  fade, and now one crash. As a play setting it stays out.
