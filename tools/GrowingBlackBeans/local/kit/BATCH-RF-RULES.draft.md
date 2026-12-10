# Phase 4, batch RF: waveydude's refusal fit on the alpha, the rules (DRAFT)

DRAFT, 7 Dec 2026. Freezes on the user's OK after RF's store is proved (`RF-STORE.json`, from night A) and after a
fresh-eyes read, before any folder is made or start 1. Its sha1 then goes in every header.

**This is a test of a candidate, not a change.** The fit is not in the control or the play settings; if it reads
better here, it goes to Vampinity as a candidate for the play settings, with these runs.

## Why
waveydude's W-40 (GreenHatBoy PR #44, v2): a refused graphics allocation packs `max(2 × refused, 8 MiB)` in whole
2 MiB slots instead of 64 MiB or more (`EDEN_UP_PACK_REFUSAL_FIT=1`), with two 2 MiB blocks held as pack destinations
(`EDEN_UP_PACK_SPARE_BLOCKS=2`). On his stack (not the alpha), the town route, 5 confirmation pairs per console: walk
frames over 250 ms 37 → 2 on 9.40 and 13 → 1 on 13.60, walk fps +4.04 on 9.40 and −0.47 on 13.60, no meltdowns with
the fit. Vampinity ported v1/v2 into T213/T215 (one plain start each, no verdict). Nothing has run it on the alpha or
on our route. a186-gbb4 is the alpha's tree plus the fit, nothing else (`a186-gbb4/README.md`).

## The build and the store
- **a186-gbb4** (01.219.930), installed in place of the alpha for this batch only, then the alpha put back.
- It computes its own store id (`0f221957…`, not the alpha's), so ws2 can't load on it. Night A builds its store
  `rf` at the title from the recipe seed `rs1`, as lane 5's were, and proves it twice: fit off and fit on must both
  boot `rf` reused with 0 left and the same known count (the fit's lines are not in the store's name).
- **The proved boot** (to fill from `RF-STORE.json` before the freeze): store `0f221957…`, reused, known __, 0 left,
  1 own record, Total Pipeline Count 1.

## The batch
a186-gbb4 as installed, base PS5, 13.60, handheld 1x, the warm field route (c4fada64155f). Every start restores its
whole cache from `rf` first. 16 starts in one sitting: 8 controls (the control env, fit off) and 8 of f (the control
env plus `EDEN_UP_PACK_REFUSAL_FIT=1` and `EDEN_UP_PACK_SPARE_BLOCKS=2`, one unit, waveydude's confirmed v2), in this
order:

`C f f C f C C f C f f C f C C f`

Mean places 8.5 each; never more than two of one kind in a row. About 4.4 h with the restores. Both sides run on the
same build and store, so the fit is the only difference. Why 8 against 8 and not L5's 4 against s: one arm, a
candidate for play, and crashes at the load are one of the things it should move; 8 a side floors at 1/12,870.

## What counts
- **A start:** the proved `rf` boot, exactly, and completed; the build line says 01.219.930 (not the alpha).
- **Proof the fit took:** in every f start, `EDEN_UP_PACK_SPARE_BLOCKS target=2 held=2` at boot, and the fit's own
  line (`EDEN_UP_PACK_REFUSAL_FIT source=…`) if any refusal came; in no control. heap.log's `EDEN_ENV` echo as usual.
- **Fewer than 6 eligible controls or 6 f starts: rerun first, or the batch is called short.** Eligibility is the
  scorer's, with the `rf` boot in place of ws2's.
- As every batch since B: a start without the whole-cache restore, or FAST, doesn't count and is rerun at the end; a
  hang stops the runner and is rerun; a crash is a result and isn't rerun. A route stop in a control or in every start
  doesn't count and is rerun; in f only, while the controls around it complete, it is a result (changes what is on
  screen).
- After the install and after any console restart, wait about 2 h before start 1 (the restart gate).

## Numbers and the call
The seven of L5 (the six of every field batch and the after-black window), two-sided permutation, **p < 0.01 on any of
the seven, either direction**; and crashes (a crash in f when no control crashed is moved).
- **Moved, better** (fewer refusals or long stalls, more room, a shorter load, a faster walk, and nothing worse): a
  candidate for the play settings, to Vampinity with the runs.
- **Moved, worse,** or better on one number and worse on another: not a candidate as it stands; reported to waveydude.
- **Quiet:** "no change seen on this route"; the fit stays a candidate only for where it was measured (the town).

Reported, not tested: frames over 250 ms in the windows after the black (waveydude's own measure), per start; the fit's
pack lines (count, freed, time taken) from its summary; the time packing takes at the black; after-black fps and the
back's busy time.

**The build-alone check** (reported, never gated): the 8 controls on a186-gbb4 against the alpha's corpus spread on
this route (1,338 warm alpha field-route runs: walk quartiles 18.85-19.29 fps, load median 21.0 s). A different store
and build; never pooled with control rows.

## Expected (written before start 1; inferred, not measured)
- **Long stalls after the black: fewer or shorter with f**, more likely than not: that is what the fit was made for,
  and the alpha's after-black stalls come with refusals.
- **Refusals:** direction not predicted; the fit changes what each refusal packs, not whether the driver refuses.
- **The walk:** quiet (waveydude: −0.47 fps on 13.60, within his spread).
- **Crashes:** none on either side (none in L5's 32 or RT's 12).
- **The build alone:** inside the alpha's spread.

## What this can and can't see
The gate load on this route, handheld, warm from a title-built store on a test build, through the field walk and the
minutes after the black. Not the town route where the fit was measured, not long or docked play, not another firmware,
not the picture. A result here is a result on a186-gbb4: the alpha with only the fit added.
