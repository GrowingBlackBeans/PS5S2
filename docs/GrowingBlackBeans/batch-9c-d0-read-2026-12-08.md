# 9c step 1, D0: eight docked controls on the alpha (8 Dec 2026)

**Found:** the alpha T186 runs the field route docked without crashing: 8 of 8 completed, on the warm store ws2.
Docked has far less memory room than handheld, but no safeguard fired docked that never fires handheld.

**So:** 9c step 2 (the 25 memory lines phase 4 called quiet handheld, off together, docked) uses the plain control
env as its base, not the control plus a pair. Its rules are frozen; it's running now, 8 v 8.

- **The runs:** `runs/GrowingBlackBeans/2026-12-08-runD0-01-C1` … `-08-C8`. Alpha T186 (01.219.028), base PS5,
  13.60, the app's menu docked, 1x. The warm field route (c4fada64155f), whole cache restored from ws2 before each
  start. All 8 booted `Console mode: Docked`, reused ws2 with 0 left to prepare, and none ran in the FAST state.
- **Declarations:** each folder's `declared.json` was written after the starts ran, from the plan; the runner's raw
  folders carry none (the field says so).

**Docked against handheld** (medians; reported, not tested). The handheld column isn't in these runs: it is L5's 16
controls of 7 Dec (`runs/GrowingBlackBeans/2026-12-07-runM1L5-*-C*`, in #90), the same alpha, env, route and store,
handheld.

| Number | Docked (8) | Handheld (16) |
|---|---|---|
| graphics refusals | 55.5 (29-79) | 4.5 (1-15) |
| seconds under 16 MiB | 172 (70-238) | 28 (8-40) |
| worst frame after the black | 7.1 s (4.5-13.4) | 2.0 s (1.1-4.8) |
| load | 52.7 s (36.7-69.9) | 20.3 s (10.9-28) |
| largest block at the black | 1,046.5 MiB (928-1,235) | 1,142 MiB (925-1,292) |
| field walk | 18.69 fps | 19.04 fps |
| after-the-black window worst | 99.0 ms | 94.8 ms |

**Reading it:** memory doesn't lower steady speed, but it costs smoothness and load time. Docked fits that:
refusals x12, time at the wall x6, a load 2.6x longer, the worst stall 3.5x longer, and the walk only ~0.35 fps
slower. No crash in 8 starts on one build says little about a crash rate: it doesn't speak for the era-B docked
rate (other builds), and it neither confirms nor rules out your v4.0b docked rate (1 in 55).

*"Largest block at the black"* is each start's last `RADV_PS5_MEMORY available_mib` before the route's line 92
(`memfree.py show`, the rule of 21 Nov), from each run's `stderr.log.gz`. (Corrected after review of #94: the median
was rounded to 1,047 without its range, and the handheld column didn't say where its runs are.)
