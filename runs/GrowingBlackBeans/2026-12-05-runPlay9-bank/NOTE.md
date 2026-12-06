# runPlay9-bank (5 Dec): hand play with the bank-hash skip alone, about 34 minutes, the env checked

Play, not a measured start: one session, alpha T186 01.219.028 as installed, handheld, the warm store reused. The
settings are runPlay7's play env (the control's settings with LP1's three lines) plus `UP_BANK_HASH_SKIP=1` alone.

- **The env that ran is this one:** heap.log echoes `EDEN_UP_BANK_HASH_SKIP=1`; app from `/app0`. These files are the
  play itself (the console's `.prev` logs); a short later start isn't packed. No new crash report.
- **By the logs:** 270 windows, 37.6 fps mean; the GPU side set the pace in all of them (fence wait 23.5 ms), as in
  plays without frame ahead. The skip acts: 2.81 M of 3.77 M bank uploads skipped (75%); 0.95 M entries were dropped
  by another write. A run of 0.7-1.3 s frames at 565-608 s came right after 90 shader builds.
- **Memory ran short:** 29 graphics refusals and 11 images that found no memory, 512x512 textures among them. The
  largest free block's median was 131 MiB, under 64 MiB in 43% of census lines.
- **What the player saw:** a bit slower than LP1's plays, a few sparse black flashes, and many textures that looked
  missing.
- One play in its own places: whether the skip or the places made the shortage can't be told. The glitch check on the
  control, with refusals and the largest block read beside it, is phase 6's.
