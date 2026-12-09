# The back thread binds every uniform buffer again on every draw

*8 Dec 2026. A source read of T191bsqWt (T191bsqW plus log-only counters); nothing new was run for it, and no fps is
claimed here.*

We looked again at three ideas for cutting work on the back thread (the thread that records the GPU commands): reuse
bindings that did not change, keep a render pass open, and skip configuring a pipeline that did not change. Most of
that is already in the build or behind a switch. The one real target left is the uniform buffers.

## What the code does

- `vk_buffer_cache.h` sets `HAS_PERSISTENT_UNIFORM_BUFFER_BINDINGS = false` for Vulkan. So in
  `BufferCache::BindHostGraphicsUniformBuffers` the dirty mask is always all ones: every enabled uniform buffer of
  every stage is bound again on every draw, even when nothing in it changed.
- The index and vertex buffers do not have this problem: they are bound only when their dirty flag is set
  (`Dirty::IndexBuffer`, `Dirty::VertexBuffers`).
- `SetUniformBuffersState` returns early when the mask and sizes are unchanged, but that only skips the setup, not the
  per-draw bind.

## What is already there, behind switches

| Idea | Switch | State |
|---|---|---|
| Keep a uniform buffer bound when nothing wrote it | `EDEN_UP_L949_UBO_KEEP` (Lichii #949, needs `EDEN_UP_FAST_DRAW`) | marked UNSAFE: verify run t84-a found 1,803 of 313,033 kept buffers changed (0.6%) |
| Close the known write paths the keep missed | `EDEN_UP_L1521_KEEP_GAPS` (Lichii #1521) | never run |
| Check every keep against a real bind | `EDEN_UP_L949_UBO_KEEP_VERIFY` | used for the verify run above |
| Keep a render pass open across a clear | `EDEN_UP_DEFERRED_CLEAR_PASS` (Lichii #699) | never run |
| Skip configuring an unchanged pipeline | `EDEN_NX2_PIPELINE_CLEAN` | never run on its own |

All five are off unless set. `EDEN_UP_FAST_DRAW`, `EDEN_UP_FAST_DRAW_OOT_EXEMPT`, `EDEN_UP_DEFERRED_CLEAR_PASS` and
`EDEN_NX2_PIPELINE_CLEAN` are part of the shader store's name, so any start with one of them on builds and uses a store
of its own; the keep switches themselves are not.

## The plan

1. **Count first (kit tr1, on T191bsqWt).** `EDEN_UP_BACK_COUNTS` and the vitals give the size of each repeat on the
   field walk before anything is changed.
2. **The uniform keep behind a verify gate (kit bc1, on T191bsqW).**
   - First a verify start: `EDEN_UP_L949_UBO_KEEP` + `EDEN_UP_L1521_KEEP_GAPS` + `_VERIFY`.
   - Any mismatch, or nothing checked, ends the kit there: the keep is not used, whatever its speed.
   - Only with zero mismatches: three keep starts against three controls. Both sides use stores of their own (the
     controls set `EDEN_UP_FAST_DRAW=0`, which turns nothing on but gives them their own store), so the keep is
     compared only with starts that built their store the same way.
3. The render pass and pipeline switches come in a later kit, each on a store of its own.

Results go in this folder when the kits have run.
