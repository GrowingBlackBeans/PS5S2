# runM1L7W-07-C3, batch L7W start 7 of 36: control (2026-12-01)

- Batch L7W, the JIT set's six lines alone (alpha T186 01.219.028, base PS5 13.60, handheld 1x, warm field route c4fada64155f, rules 01f5e7c8dbf5 in docs/GrowingBlackBeans/batch-l7w-rules/). Run on the runner (Vampinity's PR 38 at 31ace18), one sitting, the night of 2026-12-01, with the whole cache restored before every start. The read is in docs/GrowingBlackBeans/batch-l7w-read-2026-12-02.md.
- Boot warm: 80,770 known, 3 records read (3 own), Total Pipeline Count 4; settings as written. The script stopped when the WAIT at the gate timed out: EDEN_TEST wait_timeout line=92 at 174.7 s, the field minimap never gone in 60 looks, so the last push over the bridge missed the gate and the load never began. The game was still running (about 28 fps at the end); no crash, no hang, the script's own file (script=). The field walk never ended, so by the rules this control doesn't count for the six numbers; 11 controls remain.
- Field state normal (state-check: median ring words a frame 90-140 s 137k).
- Whole-cache restore before this start: copy ws2 (made 2026-11-25 06:57:21), 27 files, 2.1 GiB, 711 s, at 2026-12-01 16:37:42 (the runner's clock); read back 26 + 13 files; user-cache digest 07472daf4d3a, cache digest 48d0fe46e312 (the same in every start).
- VMA dumps left on the console: 0.
- No numbers: the route missed the gate.
