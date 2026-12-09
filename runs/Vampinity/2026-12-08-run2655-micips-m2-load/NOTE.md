# run2655-micips-m2-load

One-off checks: the cyan far-tree set build (stopped twice), the mic tracer patch without hands, and the T191bsqWo control gate.

- **Kit:** micips
- **Arm:** M2 (tracer patch + kept HQ mic port)
- **Build:** T217
- **store_at_boot:** prep_c7869791 new (0)
- **ended:** time limit (303 s)
- **Route:** short gate walk (lk)
- **Date:** 2026-12-08
- **Result:** M2: the same patch plus EDEN_UP_MIC=1, EDEN_UP_MIC_HQ=1, EDEN_UP_MIC_LOG=2, EDEN_UP_MIC_KEEP_OPEN=1, EDEN_UP_MIC_WHY=1 (no tone). ARMED; the tracer's counters read 1 each. The kept HQ port opened 0.4 s after the app started (48 kHz, 128-frame reads); its first second read average -70 dBFS, peak -55 dBFS (real input, nobody speaking); 304 level lines in the run; 0 frames went to the game, which never listened. The kit's first read said NOT JUDGED because its filter missed T217's log tag; the fixed re-read says ARMED. Town load 19.2 s; store gate 6 (T217 opened the empty store 'new (0)' again, a known pattern, not a patch finding).
- **Counted:** yes
