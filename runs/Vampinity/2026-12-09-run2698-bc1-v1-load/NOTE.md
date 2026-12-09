# run2698-bc1-v1-load

Kit bc1: the uniform keep (a port of Lichii PR #949 with #1521's gap tracking) on own shader stores, T191bsqW, the field walk. K1 = the gate on the store's test copy; KS = control with its own store; V1 = the keep with its verify (every kept bind compared). V1's gate said NOT SAFE (14,256 verify mismatches, all error lines on stage 0 slot 14), so the night stopped there by its own rule: no U start ran.

- **Kit:** bc1
- **Arm:** V1 (the keep + verify, the gate for U)
- **Build:** T191bsqW
- **host_extra:** nexHEN v1.00 loaded (one-shot, plugins.ini empty)
- **Route:** short gate walk (lk)
- **Date:** 2026-12-09
- **Result:** Store kept (gate 0); town load black 17.0 s; refused images 0; worst frame 727 ms; field fps median 17.5; frames of 5 s or more 0; junk: clean. V1 GATE: NOT SAFE (14,256 verify mismatches, 112 verify error lines, all stage 0 slot 14).
- **Counted:** no (the verify start: its gate said NOT SAFE, so the night stopped (no U start))
