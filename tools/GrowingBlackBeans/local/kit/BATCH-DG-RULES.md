# Phase 4, batch DG: batch D's G confirmed on our console, from the clean seed, the rules

FROZEN: 2026-12-02 01:46 UTC, before start 1 and before any folder was made. Don't edit: the hash is in every header.

Batch D (box 3o; waveydude's run on the 9.40, PR #53, merged 1 Dec) found one move. With the guest-write wait at
2 s instead of the control's 10 s (`EDEN_UP_GUEST_WRITE_WAIT_MS=10000` taken out), all 4 gate loads beat all 12
controls: 129-144 s against 146-170 s, two-sided p 0.0005. D's rules make any call a lead for a confirm. G's confirm
is ours (the user, 1 Dec), and it runs in the condition where it moved: the clean seed (the user, 1 Dec).

This batch asks one question: **on our console, from the same seed, does G's load move again?**

## What differs from D, and why
| | batch D (PR #53) | this batch |
|---|---|---|
| build | T186W (01.219.028, Nov 28) | the alpha T186 as installed (01.219.028, Nov 14) |
| env | the control env + `EDEN_UP_W_HEAP_RESERVE_FIX=1` | the control env + `EDEN_UP_FAULT_LOG=1`, both sides |
| console | waveydude's base PS5, 9.40 | ours, base PS5, 13.60, handheld 1x |
| cache | the clean seed (D's amendment 5), store `prep_5093ab9e` | the same rule, from our ws2: copy `cs1`, store `prep_5093ab9e` |
| route | field-to-past-field (c4fada64155f) | the same |
| starts | 12 controls, 4 each of G, J, T | 12 controls, 4 of G |

The heap reserve fix is waveydude's, built into T186W only; the installed alpha doesn't have it. The fault log is
added on both sides so that G's own waits can be seen (D couldn't). It's log only (stderr's `fault_log=1`; batch C's
probe, runM1C-29, ran it on this build: about 100 lines a start). Nothing else changes from the control env.

**If G moves again,** the finding holds beyond waveydude's setup. **If it doesn't,** this batch can't say which of
the differences above matters, or whether D's result was chance.

## The clean seed (`cs1`)
`automation/batch-dg/make-clean-seed.py` derives it from ws2 on the Pi, in the runner's copy format. It keeps:
- the recipe;
- the store folder's `prep_*` files: the store `prep_5093ab9e.*`, `prep_shader_set.*` and `prep_stores.txt`;
- `launched.json`.

It drops `vulkan_canonical.bin`, `vulkan_pipelines.bin`, `first_start.list`, `nup/` and every driver-cache file.
`cache/radv` stays as an empty folder. This is D's amendment 5 as written ("no vulkan_*.bin, no first_start.list;
cache/radv empty"). The runner puts the whole of `cs1` back before every start (`--warm-copy cs1`), as it does ws2.

**A start counts only on the clean-seed boot.** Its boot must read:
- store `prep_5093ab9e` reused, 80770 pipelines known, 0 left to prepare;
- **Total Pipeline Count 0**, where ws2 gives 4;
- no driver pipeline cache loaded, where ws2 gives "loaded".

The runner's caches line after each start says this. The own-record count is reported: D's read 0, ws2's reads 3.

## The arm
| arm | line taken out | what is really off |
|---|---|---|
| g | EDEN_UP_GUEST_WRITE_WAIT_MS | a guest write that needs a memory block waits 2 s for one (the unset default), not 10 s |

**Proof:**
- Every control shows the app's own line `EDEN_UP_GUEST_WRITE_WAIT_MS=10000: a guest write waits that long for a
  block` in heap.log; a g start must lack it. Read in L4S's 12 controls, and absent in D's G starts.
- Every start, both sides, shows `fault_log=1` in stderr's `EDEN_UP_GPU_READ on:` line.

A start that fails either doesn't count.

Order, 16 starts in four blocks of three controls and one g, with g's place moving: `C g C C | C C g C | C C C g | g C C C`.
The first start is a control. One run on the runner with `--warm-copy cs1`; batch B's amendments 2 and 3 apply.
About 3.5 h: L4B's 11.3 minutes a start, plus a longer load from the clean seed.

## What counts
As L4P, unchanged:
- A start, a control (including L7 amendment 2's cut at the close), the state rule (a median ring of k words a frame
  under 110k over 90-140 s is FAST, doesn't count, and is rerun at the end; the runner stops at the first one), and
  the reruns.
- Read against this batch's eligible controls only. **Fewer than 10: rerun controls, or the batch is called short.**
- A hang stops the runner; the rest is planned from the next number. A hang in g is a result for g ("moved: harm the
  controls don't show") and isn't rerun.
- A start whose script stops before the field walk ends doesn't count for the six numbers.
- **If the night ends early:** stop between starts; the rest runs the next night in the same order, and the read
  waits for all 16.

## Numbers
As L4P:
- survival is read apart;
- six numbers are tested: graphics refusals to script_end, largest block at the black, seconds under 16 MiB, worst
  frame after the black, load length, field-walk fps (scorer 10);
- distinct failed image shapes are reported beside the tries.

Reported, not tested:
- **The fault waits** in each start: how many, the longest, how many over 2,000 ms, and their outcomes (from
  `EDEN_UP_FAULT_WAIT end` lines);
- **every start's load, sorted, with its arm.** D's loads fell into two groups (about 142 and 166 s), with all 4 G
  starts in the fast one against 2 of 12 controls. The read says whether ours split the same way, and where g's
  starts fall.

## The calls
- **Repeated:** g's load is shorter than the controls' at two-sided permutation p < 0.01 (4 against 12; the smallest
  p is 1/1820, about 0.0005). D's G repeats on our console.
- **Moved the other way, or on another number:** named in the read, not a repeat.
- **Didn't act here:** no control shows a fault wait over 2,000 ms. A 10 s and a 2 s wait then behave the same, so
  g had nothing to change. That is the call whatever the numbers say; any move is then read as chance or as
  something else.
- **Not repeated here:** waits over 2 s were seen, and the load didn't move. "Here" means this setup, as in the
  table above.
- **Moved: harm:** a crash in g when no control crashed, or worse on any of the other five numbers at p < 0.01.
- **Hold:** fewer than 4 g starts count. **Stop:** two crashes in g end the arm.

## Expected, written before any start (inferred, not measured)
- **The seed:** loads much longer than our warm route's, near D's two and a half minutes. Memory is tight through the
  load, and the first driver-cache write in play comes later.
- **The waits:** batch C's warm probe saw two, of 2 and 95 ms. The clean seed should give more and longer waits,
  but whether any passes 2 s is the open question. If none does, the call is "didn't act here".
- **g:** if it repeats, a load shorter by about 20 s (D's 137 against 163 s), perhaps from waits that give up at 2 s
  and let the load go on. D's refusal lead (0.5 against 0.1 a start) may show again; with these counts it can't pass
  the bar.

## What this can and can't see
Identical controls give a false move on one of the six numbers in about 3-4% of arms. A false repeat (load, and
in G's direction) is rarer: about one batch in two hundred. It speaks for the clean seed on this route, handheld, alpha T186 on 13.60: not for our warm control,
long play, docked, or the picture. Nothing is adopted or removed: phase 4 explains the control.
