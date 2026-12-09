# run2654-micips-m1-load

One-off checks: the cyan far-tree set build (stopped twice), the mic tracer patch without hands, and the T191bsqWo control gate.

- **Kit:** micips
- **Arm:** M1 (tracer patch + test tone)
- **Build:** T217
- **store_at_boot:** prep_c7869791 new (0)
- **ended:** script stopped at a wait it never met (525 s)
- **Route:** short gate walk (lk)
- **Date:** 2026-12-08
- **Result:** M1: T217 with waveydude's mic tracer patch (an IPS, loaded as a mod) plus EDEN_UP_MIC=1, EDEN_UP_MIC_TEST_TONE=200 and EDEN_UP_MIC_LOG=2. ARMED: the mod was named at launch, the IPS was applied and the tracer's boot line printed; the tracer's four call counters (config, open, option, setup) read 1 each. The 200 Hz test-tone line printed; 0 level lines (in a scripted start the game never listens to the mic). Cold start (new store, no driver cache): town load 162.8 s. The script then stopped at the shop-door wait, which T217 misses on this route.
- **Counted:** yes
