# run1404-t173-preload-full

Part of the 13 Nov pass and load kits: the before-play shader pass on T162 and T173, the drain A/B at the big load on T162 and T166, and five memory arms at the load on T173.

- **Kit:** t173-preload
- **Arm:** full pass, no time limit
- **Build:** T173
- **store_at_boot:** prep_5093ab9e reused (49555)
- **ending:** crash, 2007 s
- **script:** see script.txt
- **available_vram_gib:** 6.00
- **Route:** the house-door route with a long title wait (cold start)
- **Date:** 2026-11-13
- **Result:** The full pass took 29,167 keys in 1,505 s (fast for 250 s, then about 12 a second) and ended with 29,166 of 29,167 kept. The game part then crashed at 2,007 s with a memory fault in a copy, about 380 s after the guest start: a play session in the same process as a full pass is not safe.
- **Counted:** yes
