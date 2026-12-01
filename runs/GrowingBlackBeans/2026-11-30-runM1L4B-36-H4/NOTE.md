# runM1L4B-36-H4, batch L4B start 36 of 44: h: NX2_OOT_DYNAMIC_FPS alone (the game's own fixed frame step) removed (2026-11-30)

- Batch L4B, lane 4's second mix (alpha T186 01.219.028, base PS5 13.60, handheld 1x, warm field route c4fada64155f, rules 5c3bd38d129e in docs/GrowingBlackBeans/batch-l4b-rules/). Run on the runner (Vampinity's PR 38 at 31ace18), one sitting, 30 Nov, with the whole cache restored before every start. The read of both mixes is in docs/GrowingBlackBeans/batch-l4-read-2026-11-30.md.
- Boot warm: 80,770 known, 3 records read (3 own), Total Pipeline Count 4; settings as written. The script stopped when a WAIT timed out at 288 s: EDEN_TEST steer_timeout line=57 at about 240 s, point 1 of 11, the player seen on the minimap 4 times in 299 looks. The game was still running (about 18 fps); no crash, no hang. The field walk stalled at its first point and its window never completed, so none of the six numbers exist for this start: by the rules a hold.
- Field state normal (state-check: median ring words a frame 90-140 s 142k).
- Whole-cache restore before this start: copy ws2 (made 2026-11-25 06:57:21), 27 files, 2.1 GiB, 208 s, at 2026-11-30 14:26:34 (the runner's clock); read back 26 + 13 files; user-cache digest 07472daf4d3a, cache digest 48d0fe46e312 (the same in every start).
- VMA dumps left on the console: 0.
- No numbers: the route was lost at the field walk's first point.
