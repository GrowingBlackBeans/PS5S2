# The uniform keep's split verify: no changed bytes, and a streamed-only guard that stops the other kind

*9 Dec 2026. Runs run2699-2703 (kit vk1), this PR. Verify starts only, nothing kept, so this is a correctness screen,
not a speed result and not a verdict on the keep.*

Follow-up to [uniform-keep-verify-2026-12-09.md](uniform-keep-verify-2026-12-09.md), where the verify counted 14,256
mismatches but could not say which of its two kinds they were: (1) a kept bind whose bytes changed since the previous
draw, or (2) a kept bind that this draw sends down the cached path instead of the streamed one.

## The setup
Base PS5, docked, 1x, firmware 12.40, our short gate walk (lk, 300 s), after-p1r on the test copy of the warm store.
The keep's lines move the shader stamp, so VS1 built a new fast-draw store (prep_7505d230) and VG1, VS2 and VG2 reused it
(1,553-1,562 pipelines). That is one more reason VS2, not VS1, is the yardstick for VG.
T191bsqWk = T191bsqW plus `EDEN_UP_L949_KEEP_SPLIT`, which counts the two kinds apart and, for each kind (2) bind it
logs, prints the page: GPU-modified or not, the skip size, the buffer size, and the last 32 writes noted on that page.

- **G1**: the gate start on the play env, no keep (never counted).
- **VS** (x2): the keep with its verify and the split counts (`EDEN_UP_FAST_DRAW=1`, `_OOT_EXEMPT=1`,
  `EDEN_UP_L949_UBO_KEEP=1`, `EDEN_UP_L1521_KEEP_GAPS=1`, `EDEN_UP_L949_UBO_KEEP_VERIFY=1`, `EDEN_UP_L949_KEEP_SPLIT=1`).
- **VG** (x2): VS plus `EDEN_UP_L949_KEEP_STREAMED_ONLY=1`, which refuses a keep when the bind goes down the cached path.

Rule written before the starts: kind (1) anywhere means the keep stays off. VS must show kind (2). VG must show 0 kind
(2), refuse some keeps, and each VG must still verify at least 50% as many field-walk binds as VS2 (so the guard isn't
just turning the keep off). G1 must print no keep line.

## What it showed

| start (sums of the 600-frame totals) | kind (1) changed bytes | kind (2) cached-path binds | keeps refused on the cached path | verified, whole start | verified, field walk (blocks) | field walk length | field fps |
|---|---|---|---|---|---|---|---|
| VS1 (run2700) | 0 | 13,963 | - | 4,128,385 | 2,244,900 (3) | 83 s | 17.8 |
| VG1 (run2701) | 0 | 0 | 14,823 | 4,389,745 | 1,395,150 (2) | 64 s | 17.1 |
| VS2 (run2702) | 0 | 14,280 | - | 4,203,562 | 2,302,057 (3) | 84 s | 17.9 |
| VG2 (run2703) | 0 | 0 | 13,614 | 4,288,961 | 2,222,446 (3) | 69 s | 18.1 |

The field walk column sums whole 600-frame blocks whose line falls inside the walk (its start + 10 s to the gate), so a
shorter walk can lose a block: VG1's walk ended before its third block.

- **No changed bytes anywhere.** In all four keep starts, no kept bind had bytes that changed.
- **The mismatches are all the cached-path kind**, about 14,000 per VS start, the same size as bc1's 14,256.
- **The page lines** (112 per VS start, the log's cap): every one says the page is GPU-modified, with a skip size of
  4096 and a buffer of 0x180 or 0x1b0 bytes. None shows the writer: no write noted on that page in the last 32. So the
  cache marks the page as written by the GPU, but the write that did it isn't one the keep's own list saw.
- **The guard stopped it here:** with streamed-only on, kind (2) is 0 in both VG starts (28,437 keeps refused between them).
- **It doesn't turn the keep off.** Over the whole start VG verified 104% (VG1) and 102% (VG2) of VS2's binds, and the
  field blocks after the first (the first block begins before the walk) are level or higher: second block VG1 977,591,
  VG2 922,594, VS2 923,079; third block VG2 906,586, VS2 905,958. The
  pre-registered field-walk sums (61% and 97% of VS2) also clear the 50% floor, but VG1's 61% is low only because its
  walk had two blocks to VS2's three.
- **Both VG walks were shorter.** They reached the gate about 15-20 s sooner than the VS walks (64 and 69 s against 83 and 84 s
  of field walk). Two starts against two, so this may be chance, but it is on both.
- G1 printed no keep line. G1 field fps 17.6; all five starts clean for junk, 0 refused images, worst frame 687-797 ms.

## What it means, and what it doesn't
By the rule this is GUARD HOLDS (SCREEN): with streamed-only, the verify counted no mismatch of either kind. That allows one
next step: a keep-on A/B with streamed-only against a control, where binds are actually kept. It does not say the keep
is safe or faster, and it does not say what writes those pages. The keep stays off in play.

## Caveats
- One sitting, two starts per arm.
- The link to the console was slow (an upload of 3.6 MB/s against bc1's 16.9) for reasons we don't know. It slowed the
  restore before the starts, not the starts themselves.
- The next kit (pw9, park wait) refused once on its link check (a 7.5 MB/s upload, under its floor of 10), then ran
  later the same day: its 19 runs are in #100.
- A host homebrew loader was loaded on the console for these runs (recorded in each run's declared.json).
