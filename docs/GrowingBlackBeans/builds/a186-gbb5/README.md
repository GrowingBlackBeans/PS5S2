# a186-gbb5: the alpha (T186) + measure-only instruments, for phase 6's gaps (8 Dec 2026)

**Built, not installed, never run.** An instrument build: nothing in it changes what the emulator does unless a switch
below is set, and every switch only measures. Never shared. Its runs never pool with control rows; its own controls
are gbb5 starts with every switch unset.

| | |
|---|---|
| Version | `01.219.931` (the alpha's own is `01.219.028`) |
| Code | the alpha's tree (`1215232`, tree `b61e7cd9…`, its 643 patches) + **waveydude's flash counter 1211** (GHB PR #29, unchanged, as in a186-gbb2) + **our 1310** (`tools/eglantine-patches/1310-gbb-instruments.patch`, the core half) + three port files (below) + gbb1's forced-id build line (`headless/vulkan.cmake`) |
| Store id | **forced to the alpha's**, `7f9773909a21e3689fd7c18d27a3c10c` (as a186-gbb3), so the warm store ws2 (`prep_5093ab9e`) loads. Allowed because nothing here is a translation input: see "Checked" |
| Why | phase 6's measurement gaps for register rows S1 (memory slack), S5 (copies), F3 (the back's steps), F5 (recording), plus the flash counter that F1 and M2 need. Planned 8 Dec (`drafts/phase6-measurement-gaps.md`, `sessions/2026-12-08/findings/arch/sizing.md`) |

## The switches (all off unless set; unset, each costs one test of a static)

| Switch | For | What it prints |
|---|---|---|
| `EDEN_UP_MEM_MAP_EVERY_S=<s>` (1-3600), `EDEN_UP_MEM_MAP_EVERY_MAX=<n>` (1-100, default 12) | S1 | every <s> s of census answers (needs `EDEN_UP_MEM_CENSUS=1`, on in the control), on stderr: `EDEN_UP_MEM_MAP_EVERY <n>: vma blocks …, used …, slack …; separate pools (MiB blocks/used/slack): buffers …, sparse pages …, trimmed images …; heap space pages empty=p/MiB lt5=… 5_25=… 25_50=… 50_90=… ge90=…; arena pages …`; for the first <n> lines also the allocator's full map, `mkw-vma-<pid>-9001nn.json` (read with `eglog/vmamap.py`). The map is built on the GPU thread: its cost is measured first |
| `EDEN_UP_UPLOAD_BYTES=1` | S5 | every 5 s, on stderr, from the uploading thread: `EDEN_UP_UPLOAD_BYTES window_ms=… calls=… copies=… bytes=… largest=… mapped=1`. Counts every buffer-cache upload from guest memory (all paths pass `BufferCache::UploadMemory`) |
| `EDEN_UP_GPU_THREAD_CPU=1` | F3, F5 | every 5 s from each of the three threads, on stdout (heap.log): `EDEN_UP_GPU_THREAD_CPU name=GPU\|GPUBack\|VulkanWorker cpu_ms=… wall_ms=… calls=…`, the thread's own CPU clock (the only one this firmware answers); `cpu_ms=-1` if the clock check failed |
| `EDEN_SAMPLE_THREADS=…,VulkanWorker` | F5 | the alpha's sampler now also knows `VulkanWorker` (index 8, appended; old indices unchanged). Read with `eglog/samples.py` and **this build's** ELF |
| `EDEN_UP_FLASH_COUNT=1` | F1, M2 | waveydude's shown-frame flash counter (1211), as in a186-gbb2 |

## Files
- core (the Eglantine submodule, through `1310`): `gpu_thread.cpp`, `gpu_split.cpp`, `vk_scheduler.cpp` (one tick
  call each), `buffer_cache/buffer_cache.h` (the upload count), `memory_census.h` (a declaration),
  `vk_texture_cache.cpp` (the clocked map, beside the alpha's two map triggers);
- port: `headless/performance.cpp` (`eden_thread_cpu_tick`), `headless/heap_arenas.inc` (`eden_heap_page_map`, a
  read-only walk of the per-page live bytes the heap always keeps), `headless/mkw_native_sample.inc` (VulkanWorker).

## Not in it (and why)
- **A trace of every direct-memory allocation** (gap 8's first idea): dropped 8 Dec. The pool walk shows the pool has
  almost no holes at the wall; the slack is inside the holders, which the clocked maps see.
- **Frame pointers for the sampler** (`EDEN_SAMPLER_FRAME_POINTERS=ON`): a compile flag, would change the code
  everywhere. Only if the sampler's "unplaced" share is large on this build.
- **A per-draw timer of the back's steps**: the sampler comes first; a timer only if it can't place enough samples.

## Checked (8 Dec, 20:06 UTC)
- `BUILD-EXIT=0` (`/work2/build-a186-gbb5.log`, script `/work2/build-a186-gbb5.sh`); the six `[ANCHOR-SKIPPED]` lines
  are the same six as a186-gbb4's.
- **The store id:** the log reads `EDEN translation id FORCED to 7f9773909a21e3689fd7c18d27a3c10c`, and the
  translation inputs' own hash (`translation_inputs.txt`, 418 files) is **`0f221957a55ac99a…`, the same as a186-gbb2
  and -gbb4 computed from the alpha's code**: no input of the id changed, so forcing the alpha's id is honest and ws2
  is the right store. None of the 13 changed files is in the inventory.
- In `eboot.bin`: every switch name, every new line's format string, and `VulkanWorker`; `contentVersion` 01.219.931.
- In the ELF: `eden_thread_cpu_tick`, `eden_heap_page_map` and `eden_vma_probe` are defined (a weak hook that failed
  to link would silently do nothing).
- `1211` and `1310` apply in order on a fresh tree (`tools/apply-eglantine-patches.sh` finds both applied).
- **Not checked yet: anything on the console.** First job there: gbb5 with every switch unset against the alpha
  (is it the same build in practice), then each switch's own cost, 4 a side (piece 4).

| | |
|---|---|
| eboot sha256 | `3736d899a0bc5a9e…` |
| Source | container `eps5-build`, `/work2/alpha-t186`, branch `a186-gbb5` (from `1215232`), commit `8bbce5f`; pushed nowhere. Bundle: `eps5-build-tree/alpha-t186-2026-12-08.bundle` (restored and checked) |
| Symbols | `/work2/keep/a186-gbb5-llvm-pie.elf`, copied to `eps5-build-tree/symbols/` (sha256 `19cb988ba908c867…`). Read sampler windows from this build with this ELF |

**Install: not before phase 4's runs are done** (the alpha stays installed through phase 4). Then as a186-gbb4:
replace the files inside the console's `PPSA98515/` with this folder's, reboot, wait ~2 h; the alpha back the same way.

**Credit:** the flash counter (1211) is waveydude's; the sampler and the two map triggers it sits beside are in the
alpha (Vampinity's tree, our 0731/0886 lineage); the readers are `eglog/vmamap.py` and `eglog/samples.py`.
