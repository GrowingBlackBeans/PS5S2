# run2703-vk1-vg2-load

Kit vk1 (the split verify): T191bsqWk is T191bsqW plus EDEN_UP_L949_KEEP_SPLIT, which makes the uniform keep's verify count its two kinds of mismatch apart: (1) a kept bind whose bytes changed, (2) a kept bind sent down the cached path. G1 = the gate on the store's test copy (no keep); VS = the keep with its verify; VG = the same plus EDEN_UP_L949_KEEP_STREAMED_ONLY (refuse a keep on the cached path). Nothing is ever kept: every start is a verify start. Result: kind (1) 0 in every start; kind (2) only in VS (13,963 and 14,280), 0 in VG (28,437 keeps refused). A screen, not a speed result.

- **Kit:** vk1
- **Arm:** VG2 (VS + streamed-only guard)
- **Build:** T191bsqWk
- **host_extra:** nexHEN v1.00 loaded (one-shot, plugins.ini empty)
- **Route:** short gate walk (lk)
- **Date:** 2026-12-09
- **Result:** Store kept (gate 0); town load black 16.0 s; refused images 0; worst frame 713 ms; field fps median 18.1; junk: clean. Split: kind (1) 0, kind (2) 0; 13,614 keeps refused on the cached path; field walk verified 2,222,446.
- **Counted:** no (a verify start (a screen, nothing kept))
