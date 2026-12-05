# run2574-l6ccross-ws2-load

Fresh-boot cross test: the first 8 starts after a fresh console boot, testing whether the town-load glitch appears on the old build (T191bsq) or the new build (T191bsqW), on the short gate walk (lk) and the long shop walk (sr), two runs per cell. All 8 were clean. Earlier the same day the new build on the short walk flashed the glitch repeatedly within a long play sitting, so the glitch seems to need a long session. Whether the new build is worse than the old one within a long session is a separate, still-open question, planned for a long-running both-builds test.

- **Build:** T191bsqW
- **MAX_RESOLUTION:** on
- **W switches (heap reserve / unmap roundup / fast clock):** off
- **Route:** long shop walk (sr)
- **Date:** 2026-12-04
- **Result:** new build, long walk: clean (1 refused graphics request, recovered, no visible glitch).
