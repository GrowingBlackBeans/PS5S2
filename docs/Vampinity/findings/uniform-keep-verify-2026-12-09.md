# The uniform keep isn't safe yet: its verify start found stale constant buffers

*9 Dec 2026. Runs run2696-2698 (kit bc1), this PR. One verify start, so this is a correctness result, not a speed one.*

`EDEN_UP_L949_UBO_KEEP` (a port of Lichii PR #949) skips re-uploading a uniform buffer when the bind looks unchanged;
`EDEN_UP_L1521_KEEP_GAPS` (from Lichii PR #1521) ends a keep when it sees a write that could change the buffer. With
`EDEN_UP_L949_UBO_KEEP_VERIFY=1` nothing is kept: every bind that would have been kept is compared with a real upload.
All off unless set. They act only with `EDEN_UP_FAST_DRAW=1` (and `_OOT_EXEMPT=1`), which gives the start a shader store
of its own.

## The setup
Base PS5, docked, 1x, firmware 12.40, T191bsqW, our short gate walk (lk, 300 s). K1 = the play env on the test copy of
the warm store; KS1 = K + `EDEN_UP_FAST_DRAW=0` + the keep's stats line (a store of its own); V1 = the keep with its
verify. Kit rule written before the start: V1 must show 0 mismatches, or no keep start runs.

## What V1 showed
- **14,256 verify mismatches** in the 600-frame totals (which run to app 273.7 s): about 1 in 300 of the ~4.18 M binds
  the keep would have kept (and checked), about 1 in 2,000 of all uniform binds. None up to app 91.7 s; the first come in
  the block from 91.7 to 117.9 s, and every block after that has them (575 to 4,769).
- **All 112 error lines are one bind:** stage 0 (vertex), constant buffer slot 14, "is no longer streamed", at two
  addresses. The error lines are a capped sample (112 of 14,256), so other binds may mismatch too; the totals don't say
  which.
- **The gap tracker's counters:** DMA clears 2,048; DMA copies from memory no GPU wrote 0; inline uploads in place 0;
  keeps ended by a submitted list 0. Whatever changes the buffer isn't one of the writes it counts.
- So with the keep on, about 1 in 300 kept binds would have used stale data (at least the vertex-stage slot 14 binds the
  error lines show): wrong pictures are the likely result, not measured here.

By the kit's rule the night stopped there; no keep start (U) ran, so there is no speed number for the keep.

## Also from these runs
- K1 field fps 18.2 and KS1 18.1 (the kit's reader, field walk only), inside the 17.6-18.5 range of the park-wait controls. Field fps for V1 was 17.5,
  with the verify's extra work.
- A host homebrew loader was loaded on the console for these runs (recorded in each run's declared.json); K1 sat in the
  usual range.

## Next
Find the writer of that buffer (or keep slot 14 out of the keep), then a verify-only start again before any speed test.
