# run2699-vk1-g1-load

Kit vk1 (the split verify): T191bsqWk is T191bsqW plus EDEN_UP_L949_KEEP_SPLIT, which makes the uniform keep's verify count its two kinds of mismatch apart: (1) a kept bind whose bytes changed, (2) a kept bind sent down the cached path. G1 = the gate on the store's test copy (no keep); VS = the keep with its verify; VG = the same plus EDEN_UP_L949_KEEP_STREAMED_ONLY (refuse a keep on the cached path). Nothing is ever kept: every start is a verify start. Result: kind (1) 0 in every start; kind (2) only in VS (13,963 and 14,280), 0 in VG (28,437 keeps refused). A screen, not a speed result.

- **Kit:** vk1
- **Arm:** G1 (the gate + warm-up, no keep)
- **Build:** T191bsqWk
- **host_extra:** nexHEN v1.00 loaded (one-shot, plugins.ini empty)
- **Route:** short gate walk (lk)
- **Date:** 2026-12-09
- **Result:** Store kept (gate 0); town load black 16.2 s; refused images 0; worst frame 687 ms; field fps median 17.6; frames of 5 s or more 0; junk: clean. No keep line (as the rule wants).
- **Counted:** no (the gate start, never counted)
