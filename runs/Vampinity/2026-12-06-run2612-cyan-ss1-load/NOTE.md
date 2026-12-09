# run2612-cyan-ss1-load

One-off checks: the cyan far-tree set build (stopped twice), the mic tracer patch without hands, and the T191bsqWo control gate.

- **Kit:** cyan
- **Arm:** SS1 (set build with EDEN_UP_SHADOW_REGISTERS=1)
- **Build:** T191bsqW
- **store_at_boot:** prep_65c62bd3 new (0)
- **ended:** stopped on request (744 s)
- **Route:** route-field.txt
- **Date:** 2026-12-06
- **Result:** SS1, the whole-set shader pass on T191bsqW with EDEN_UP_SHADOW_REGISTERS=1, building a new store (prep_65c62bd3) on a test copy, so the warm starts after it could test the cyan far-tree fix. Stopped on request after 744 s, long before the pass could finish, because the console was needed. The set gate reads NOT SHOWN; no warm start ran.
- **Counted:** no (stopped on request early in the set pass (the console was needed); nothing to judge)
