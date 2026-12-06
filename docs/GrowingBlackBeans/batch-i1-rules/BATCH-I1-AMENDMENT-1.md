# Batch I1, amendment 1: arm s also times GPU passes (1 Dec 2026, 15:00 UTC, before start 1)

The rules (`BATCH-I1-RULES.md`, sha1 b850d5cfb460) call arm s's line "misnamed: no pass timing in the alpha". **That's
wrong.** Vampinity pointed to it on GHB #7 (1 Dec, 14:55 UTC), and the alpha source confirms it: `EDEN_UP_GPU_PASS_TIME=1`
also turns on the per-pass GPU probe in the front (`headless/gpu_pass_probe.h`, the recording half; `gpu_time_probe.inc`,
the timestamps), added in GHB `source/T180/front-t134-to-t180.diff`. The installed eboot carries `EDEN_GPU_PASS_BUCKET`.
The earlier search read only part of its hit list and never looked in `headless/` for timestamp writes.

What changes, and what doesn't:
- **Arm s also prints**, to heap.log every 5 s: `EDEN_GPU_PASS wall_ms=… frames=… gpu_ms=… busy_ms=… stamps=… failed=…`
  and one `EDEN_GPU_PASS_BUCKET <kind> mib=… gpu_ms=… per_frame_ms=… share=…% passes=… draws=…` per kind of work: each
  render target of 64 MiB and more by size and format, the smaller targets together, uploads, ASTC decodes, copies and
  blits, downloads, the game's compute, other. So arm s gives the primer's first backlog item, **which pass holds the
  GPU's 38-41 ms on the field walk**, as well as the frame shape, the game speed and the load census.
- **Its cost, by the source:** one GPU timestamp event per stamp, at each render pass's edges and around the tagged work,
  written at the bottom of the pipe; the queries are reset from the host, so no reset (and none of its flushes) is
  recorded. If the driver lacks host query reset the probe stays off and prints `EDEN_GPU_PASS failed=no_host_query_reset`.
  So s's cost is more than "a flag test a present", and the cost check matters more for s than for p or l. The call
  stands as frozen: if s moves a number, its readings carry the move as a caveat.
- **The reading** (`instruments.py passes RUN`, self-tested): heap.log lines carry no time, so the reader fits the start
  of heap.log's `EDEN_VULKAN_FRAME` 5 s lines to the app's 5 s fps lines (the smallest mean fps difference, ends within
  1.5 s), and gives each pass report the time of the frame line before it. On a real control the fit is 0.05 fps over 78
  windows; the two sets of windows aren't in step, so a heap.log time is good to about ±3 s, inside a 60 s walk window.
  It reports GPU ms a frame on the field walk and after the black, and the ten largest kinds with their ms a frame and share.
- **Unchanged:** the arms, the order, the proofs (s's proof stays its eden_log shape line), the six numbers and the calls.
  No folder's env changes; the folders carry the rules' sha1, unchanged.

Vampinity has a test window queued with the same switch on; the two can be compared once both are in.
