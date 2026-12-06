# runPlay9-ahead (5 Dec): hand play with frame ahead and its guards, about 58 minutes, the env checked

Play, not a measured start: one session, alpha T186 01.219.028 as installed, handheld, the warm store reused. The
settings are runPlay7's play env (the control's settings with LP1's three lines) plus frame ahead
(`NX2_FRAMES_AHEAD`, `GUEST_SWAP_AHEAD_MIB`), the copy guard (`UP_AHEAD_GUARD`), `GBB_GUARD_EARLY`, read sync
(`UP_AHEAD_READ_SYNC`) and our `GBB_READ_SYNC_PENDING`.

- **The env that ran is this one:** heap.log echoes the frame-ahead lines; app from `/app0`. These files are the
  play itself (the console's `.prev` logs); a short later start isn't packed. No new crash report.
- **By the logs:** 644 windows, 28.2 fps mean; the game's CPU set the pace in 99% of them (fence wait 0.2 ms). Read
  sync was busy: 3.69 M syncs, summed waits about 7.5 s per 10 s (threads overlap, so not all of it is on the game's
  path), and PENDING skipped only about 5% of them. The copy guard copied about 30,000 pages per 5 s; its pool peaked
  at 747 of 2,048. 0 graphics refusals; the largest free block's median was 306 MiB.
- **What the player saw:** much slower than LP1's plays, with no broken or black frames and no skips.
- One play in its own places: figures, not a verdict on frame ahead. The fair test (read sync's cost, measured with a
  flash count) is phase 6's.
