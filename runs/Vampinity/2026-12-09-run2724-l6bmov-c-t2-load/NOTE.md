# run2724-l6bmov-c-t2-load

Lane 6b: do the two AV1 decoder lines in the play env (EDEN_NX2_AV1_THREADS=8, EDEN_NX2_AV1_FRAME_DELAY=4) change how the movies play? Arms: c = both on (as in play), t = THREADS removed, f = FRAME_DELAY removed. Build T191bsqW with the v4.0d play env, the first-start opening route (route-v10e, 1,000 s cap). One sitting per arm: a warm-up start (t1) builds the arm's own route-warm store on an empty cache, then measured starts (t2, t3) on it. The measure written down first: movie 2's body (C+5 to C+150 s): decode fps, late-dropped frames, the worst 5 s frame line. Movie 1 (the 27.6 s clip during the load) is a second figure, never pooled.

- **Kit:** kit v10d (9 Dec evening): its store gate misread the reused store as new on every t2, so each arm stopped after t2 (an error in the kit's own gate; the app reused the store); no start of this kit is counted
- **Arm:** c (control: both AV1 lines on, as in play)
- **Start:** c-t2 (measured)
- **Build:** T191bsqW, v4.0d play env
- **Route:** first-start opening (route-v10e, 1,000 s cap)
- **Date:** 2026-12-09
- **Ending:** script_end
- **Result:** Movie 2 (C+5..C+150): 9,238 frames, 59.9 fps, 16 late dropped (body 13), worst 5 s frame line 64.1 ms, 5 pipelines built in the window. Movie 1 (second figure): 49.38 fps, 195 late dropped, worst 94.7 ms.
- **Counted:** no (kit v10d's store gate misread the reused store (an error in the kit's own gate); its read stopped the arm)
