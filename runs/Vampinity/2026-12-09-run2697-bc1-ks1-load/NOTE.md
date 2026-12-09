# run2697-bc1-ks1-load

Kit bc1: the uniform keep (a port of Lichii PR #949 with #1521's gap tracking) on own shader stores, T191bsqW, the field walk. K1 = the gate on the store's test copy; KS = control with its own store; V1 = the keep with its verify (every kept bind compared). V1's gate said NOT SAFE (14,256 verify mismatches, all error lines on stage 0 slot 14), so the night stopped there by its own rule: no U start ran.

- **Kit:** bc1
- **Arm:** KS1 (control, builds its own store, not counted)
- **Build:** T191bsqW
- **host_extra:** nexHEN v1.00 loaded (one-shot, plugins.ini empty)
- **Route:** short gate walk (lk)
- **Date:** 2026-12-09
- **Result:** Store kept (gate 0); town load black 16.7 s; refused images 0; worst frame 678 ms; field fps median 18.1; frames of 5 s or more 0; junk: clean.
- **Counted:** no (builds KS's store (never counted))
