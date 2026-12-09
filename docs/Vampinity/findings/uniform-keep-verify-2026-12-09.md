# The uniform keep stays off: its verify start counted mismatches we can't sort yet

*9 Dec 2026. Runs run2696-2698 (kit bc1), this PR. One verify start, so this is a correctness result, not a speed one.*

`EDEN_UP_L949_UBO_KEEP` (a port of Lichii PR #949) skips re-uploading a uniform buffer when the bind looks unchanged;
`EDEN_UP_L1521_KEEP_GAPS` (from Lichii PR #1521) ends a keep when it sees a write that could change the buffer. With
`EDEN_UP_L949_UBO_KEEP_VERIFY=1` nothing is kept: every bind that would have been kept is checked instead.
All off unless set. They act only with `EDEN_UP_FAST_DRAW=1` (and `_OOT_EXEMPT=1`), which gives the start a shader store
of its own.

## The setup
Base PS5, docked, 1x, firmware 12.40, T191bsqW, our short gate walk (lk, 300 s). K1 = the play env on the test copy of
the warm store; KS1 = K + `EDEN_UP_FAST_DRAW=0` + the keep's stats line (a store of its own); V1 = the keep with its
verify. Kit rule written before the start: V1 must show 0 mismatches, or no keep start runs.

## What V1 showed
- **14,256 verify mismatches** in the 600-frame totals (which run to app 273.7 s), against ~4.18 M binds the keep would
  have kept. None up to app 91.7 s; the first come in the block from 91.7 to 117.9 s, and every block after that has them
  (575 to 4,769).
- **The verify counts two different things as a mismatch** (read in our source): a kept bind whose bytes changed since
  the previous draw, and a kept bind that this draw sends down the cached path instead of the streamed one (most likely
  because the cache marks that memory as written by the GPU). A bind can count once for each.
- **All 112 logged lines are the second kind:** stage 0 (vertex), constant buffer slot 14, "is no longer streamed", at
  49 addresses, in two sizes (+0x180 and +0x1b0). The log stops after 16 mismatches per 600 frames, so these are the first 16 of each of the 7 blocks; the 7th block's
  lines come after the last total (273.7 s) and have no total, so 14,256 leaves out an uncounted last block.
- The cache marks GPU writes per memory page, not per byte, while the keep's own write list is byte exact, and the GPU
  writes the buffer cache marks are also noted to the keep (a write into the buffer ends the keep before any check). So
  these lines most likely come from GPU writes next to the buffer on the same page, where the kept bytes would still
  have been right. That is not shown yet, and the first kind (bytes that changed) may be in the unlogged part of the
  count: the totals don't say how many of each.
- The gap tracker's counters: DMA clears 2,048; DMA copies from memory no GPU wrote 0; inline uploads in place 0; keeps
  ended by a submitted list 0.

By the kit's rule the night stopped there; no keep start (U) ran, so there is no speed number for the keep either.

## Also from these runs
- K1 field fps 18.2 and KS1 18.1 (the kit's reader, field walk only), inside the 17.6-18.5 range of the park-wait
  controls. Field fps for V1 was 17.5, with the verify's extra work.
- A host homebrew loader was loaded on the console for these runs (recorded in each run's declared.json); K1 sat in the
  usual range.

## Next
A verify build that counts the two kinds apart and logs which write marked the range, then a verify-only start before
any speed test. Until then the keep stays off.
