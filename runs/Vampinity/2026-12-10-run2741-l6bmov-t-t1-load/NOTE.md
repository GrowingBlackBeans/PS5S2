# run2741-l6bmov-t-t1-load

Lane 6b: do the two AV1 decoder lines in the play env (EDEN_NX2_AV1_THREADS=8, EDEN_NX2_AV1_FRAME_DELAY=4) change how the movies play? Arms: c = both on (as in play), t = THREADS removed, f = FRAME_DELAY removed. Build T191bsqW with the v4.0d play env, the first-start opening route (route-v10e, 1,000 s cap). One sitting per arm: a warm-up start (t1) builds the arm's own route-warm store on an empty cache, then measured starts (t2, t3) on it. The measure written down first: movie 2's body (C+5 to C+150 s): decode fps, late-dropped frames, the worst 5 s frame line. Movie 1 (the 27.6 s clip during the load) is a second figure, never pooled.

- **Kit:** kit v10e4 (10 Dec morning): arms t and f; f was stopped after f-t2 because the console was needed (f-t3 not begun)
- **Arm:** t (EDEN_NX2_AV1_THREADS=8 removed)
- **Start:** t-t1 (warm-up)
- **Build:** T191bsqW, v4.0d play env
- **Route:** first-start opening (route-v10e, 1,000 s cap)
- **Date:** 2026-12-10
- **Ending:** script_end
- **Result:** Movie 2 (C+5..C+150): 9,240 frames, 59.9 fps, 14 late dropped (body 10), worst 5 s frame line 63.3 ms, 2 pipelines built in the window. Movie 1 (second figure): 57.21 fps, 29 late dropped, worst 210.4 ms.
- **Counted:** no (the warm-up start (it builds the arm's store))
