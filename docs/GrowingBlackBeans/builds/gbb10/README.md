# t134-gbb10: waveydude's W-23 guard-order marker (patch 0937, was 0936)

> **Renumbered 16 Nov 2026.** The patch file is now
> `tools/eglantine-patches/0937-gbb-waveydude-w23-order-probe.patch` (commit `7ba630d` on
> `gbb-t134`). waveydude already had an 0936 of his own — `0936-ocarina-pipeline-oom-wait-recovery`
> on the unmerged GreenHatBoy branch `w19-pipeline-oom-recovery` — and two patches under one number
> break searching by patch number, which is how the standing rule says to look for prior work.
> Content, switch and apply order are unchanged, so the built package (01.219.926) is unaffected;
> the build commit `d4830fb` still says 0936 and is left as it stands.

GrowingBlackBeans, 15 Nov 2026. **01.219.926**, in `EglantinePS5-package/t134-gbb10`, commit `d4830fb`.
Symbols at `/work2/keep/t134-gbb10-llvm-pie.elf`. Built with `EDEN_SKIP_SOURCE_CHECKS=1`, BUILD-EXIT=0,
switch and log text confirmed in the eboot.

**Author of the change: waveydude** (W-23, "Trace two-slot guard markers during semaphore suspension",
GreenHatBoy discussion 2, comment 19600367). Ported unchanged, log text kept so his tools read our logs.
Taken as Vampinity's `1038` **plus its checker fix `1039`** from `source/T184`, folded into one patch.

| Switch | What |
|---|---|
| `EDEN_UP_AHEAD_GUARD_ORDER_PROBE=1` | Boot, off by default. **Needs `EDEN_UP_AHEAD_GUARD_SLOTS=2`**; does nothing without it. On each present, when the guard's `BackPassed` marker runs, checks whether a channel is suspended on a semaphore while that present's fence is still pending. Each hit counts; the first 16 and every 64th log `EDEN_AHEAD_GUARD_ORDER present #N marker ran with a suspended channel and pending fence (id, value), count C`. `BackPassed` runs as before either way. |

## Why 1039 and not 1038 alone

1038 calls `getenv` on the GPU thread **for every present whenever two guard slots are set**, probe or
not, and captures three extra values in every callback. 1039 reads the switch once into a static and, when
it is unset, queues the exact pre-patch callback. So with this build, probe off costs nothing per present.
Building 1038 alone would have put a per-present `getenv` into every frame-ahead run we do — the kind of
instrument cost we are careful about elsewhere.

## What is NOT in this build

- **W-24, the resume probe** (`EDEN_UP_AHEAD_GUARD_RESUME_PROBE`, Vampinity's `1062`). Two of its three
  files apply to T134; `src/video_core/ahead_guard.h` does not. It needs a real port, not a cherry-pick,
  so it is a separate decision and a separate build.
- **`EDEN_UP_LISTWAIT_STATS`** (Vampinity's `1090`, T186). Touches 12 files; `gpu_split.cpp` does not apply
  on T134. Also a port job.

## The counter does not reset

It is a function-local `static std::atomic<u64>`, cumulative for the whole session, logged at the first 16
hits and then every 64th. Vampinity suggested resetting it per stop. **No code change is needed for the
four-stop route:** each line carries both the running `count` and a timestamp, so per-stop counts come out
by differencing the lines inside each stand — to within 64, which is fine if a stop produces hundreds and
coarse if it produces a handful. If it turns out to be a handful, that is itself the answer.

## It is a frame-ahead-ON instrument

Two guard slots only exist with the frame-ahead machinery on. A probe run is therefore the **control**
configuration (our everyday env) plus the probe — it cannot be folded into the frame-ahead-off arm.

## Tested

Host build only. `BUILD-EXIT=0`; `EDEN_UP_AHEAD_GUARD_ORDER_PROBE` and the `EDEN_AHEAD_GUARD_ORDER present`
log text are both in the eboot; `contentVersion` is `01.219.926`; gbb9's `EDEN_GBB_LOG_SESSION` is still
there. The patch reverse-checks against the tree.

**Not run on a console.** What a run adds: whether the marker fires at all at our stops, and at what rate.
waveydude's ask was 60 s at B and D; the scripted route gives that plus A and C for free.
