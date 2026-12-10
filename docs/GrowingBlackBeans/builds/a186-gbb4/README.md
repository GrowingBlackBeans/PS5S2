# a186-gbb4: the alpha (T186) + waveydude's refusal fit, for batch RF (6 Dec 2026)

**Built, not installed, never run.** A test build: no forced store id, never shared, its runs never pool with
control rows.

| | |
|---|---|
| Version | `01.219.930` (the alpha's own is `01.219.028`) |
| Code | the alpha's tree (`b61e7cd9…`, GHB `source/` chain, its 643 patches; no 1211, no 1290) + **waveydude's W-40 refusal fit, v2** (GreenHatBoy PR #44, `patches/waveydude/w40-pack-refusal-fit.patch`), ported by function |
| The switches | `EDEN_UP_PACK_REFUSAL_FIT=1` (exactly `1`): a refused graphics allocation packs `max(2 × refused, 8 MiB)` in whole 2 MiB slots instead of 64 MiB or more, keeps the full search depth, stops after three failed slots, retries the driver's allocation once, and asks 64 MiB only on a second refusal. `EDEN_UP_PACK_SPARE_BLOCKS=<n>` (waveydude uses 2; only with `EDEN_GUEST_SWAP=3`, the control's): n 2 MiB blocks held as destinations for a refusal's pack. **Both unset, the build does what the alpha does**: every changed branch was checked to fall back to the alpha's code |
| What it logs | with the fit on: `EDEN_UP_PACK_REFUSAL_FIT source=… kind=… refused=… asked=… freed=… took_us=…` for the first 200 attempts, then a `summary` line at most every 10 s; `driver_keep=ring/marker … placement=high` at boot; `EDEN_UP_PACK_SPARE_BLOCKS target=… held=…` when spares are on. Unset: nothing new |
| How it was ported | the outer files from the patch as it is, except three guest-memory-service hunks written by hand (the alpha has no prepack trace line; its `PackOnRefusal` takes no path argument). The allocator half (waveydude's tree has its own allocator file; the alpha generates it) is a strict pass in `tools/prepare-vulkan-port.py` that stops the build if any of its 9 anchors misses. The link wrap `--wrap=eden_radv_private_radv_ps5_memory_alloc` is in `tools/link-headless-native.sh` |
| Checked | host test `tools/test-refusal-fit.cpp` passes unset, set and `=2`; the regenerated graphics sources differ from the alpha's only in the allocator (+32 lines); the build's six `[ANCHOR-SKIPPED]` lines are the same six as a186-gbb2 and -gbb3; `BUILD-EXIT=0`; both switch names and the fit's log lines are in `eboot.bin`; the link map carries `__wrap_eden_radv_private_radv_ps5_memory_alloc` |
| **Store id** | **`0f221957a55ac99ad7938309ac659739`, computed, not the alpha's `7f977390…`.** The fit is not the cause: none of its files is a translation input, and a186-gbb2 (alpha + 1211, unforced) computed the same `0f221957…`. Any rebuild of the alpha's code here computes it. So the warm store `prep_5093ab9e` will **not** load: a first boot reads `store prep_… new`. How the batch handles this is a decision before its rules freeze |
| eboot sha256 | `6f5633c6c336db91…` |
| Source | container `eps5-build`, `/work2/alpha-t186`, branch `a186-gbb4` (from `1215232`, the pure T186 source), commit `2d7cd39`; pushed nowhere. Bundle: `eps5-build-tree/alpha-t186-2026-12-06.bundle` (restored and checked) |
| Symbols | `/work2/keep/a186-gbb4-llvm-pie.elf`, copied to `eps5-build-tree/symbols/` (sha256 `7f4707abdf1ed5da…`) |
| Build log | container `/work2/build-a186-gbb4.log`; build script `/work2/build-a186-gbb4.sh` (build-a186.sh without the forced id) |

**Install (only when batch RF runs, after lane 5):** replace the files inside the console's `PPSA98515/` with this
folder's (never rename or replace the folder itself), reboot, and wait ~2 h before the batch. Put
`alpha-T186/PPSA98515` back the same way afterwards.

**Credit:** the fit and its spares are waveydude's (W-40, PR #44); Vampinity ported v1/v2 into T213/T215 on his own
chain. This build is only the port onto the alpha.
