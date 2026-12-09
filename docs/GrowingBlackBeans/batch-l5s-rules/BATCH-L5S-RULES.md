# Phase 4, batch L5S: lane 5's moved mixes split line by line, the rules

FROZEN: 2026-12-08 09:14 UTC (8 Dec), on the user's OK, before sitting 1's folders or first start. Don't edit: the hash is in every header. The draft before is `BATCH-L5S-RULES.draft.md`. Each sitting's proved boots are in `L5S-STORES.json`; its sha1 at that sitting's freeze is in `automation/batch-l5s/<sitting>-frozen.json`.

**This is a test, not a removal.** Every line below stays on in the control and in the play settings whatever L5S finds;
the play settings change only through Vampinity.

## Why
L5 (7 Dec, `read-L5.txt`, 32 of 32, 16 eligible controls) called both mixes **moved** against the store control s:
- **m, the memory mix (6 lines out):** 5 of 7 numbers, each p 0.002. Refusals 27-44 against 0-14, the room at the black
  835-1,057 against 1,106-1,347 MiB, time under 16 MiB 60-210 against 20-32 s, the worst stall after the black
  6.0-12.1 against 1.1-2.4 s, the load 31-34 against 10-25 s. The field walk didn't move.
- **r, the runtime mix (5 lines out):** the field walk 18.47-18.95 against 18.69-19.33 fps (p 0.006) and the after-black
  window 96.4-99.6 against 93.0-96.6 ms (p 0.004).
- **s against the controls:** quiet on all seven. A store built at the title boots like ws2 on this route.

L5's rules: "a moved mix is split line by line (a single per line, each on its own title-built store, with a store
control again), frozen before its first start." All 11 lines are in the store's name (checked by
`automation/batch-l5s/make-build-plan.py` against the alpha's TranslationSwitches), so each single needs its own store.

## The singles
Each is the control minus **one** line (it takes its default), on its own store `l5s-<key>`:

| key | line | from | sitting |
|---|---|---|---|
| m1 | `EDEN_STREAM_RING_MIB` | m | 1 |
| m2 | `EDEN_TC_SCRATCH_KEEP_MIB` | m | 1 |
| m3 | `EDEN_NX2_TRANSCODE_KEEP_MIB` | m | 2 |
| m4 | `EDEN_GMMU_SPARSE` | m | 2 |
| m5 | `EDEN_PS5_LAZY_PRESENT` | m | 3 |
| m6 | `EDEN_VMA_BLOCK_MIB` | m | 3 |
| r1 | `EDEN_NX2_RESNAPSHOT` | r | 4 |
| r2 | `EDEN_NX2_DOWNLOAD_GUARDS` | r | 4 |
| r3 | `EDEN_UP_FRITCHII_GRHAND` | r | 5 |
| r4 | `EDEN_NX2_TRANSCODE_THREADS` | r | 5 |
| r5 | `EDEN_NX2_PIPELINE_WORKERS` | r | 6 |

**The store control stays s** on `l5-s` (proved 7 Dec: `prep_5093ab9e`, 80,770 known, 0 left, 1 own, TPC 1). It is not
rebuilt; every sitting has its own s starts.

## Pairs, for the Pi's room (7 Dec)
A store copy is about 2.1 GB and the runner keeps 5 GB free after every copy, so with about 16 GB free the Pi holds two
new stores' four saves, not three stores' six. Each sitting is one pair: its builds (`build-<a>-<b>.json`, 6 starts,
about 5-7 h), then its batch. **Before the next pair's builds:** that sitting read, its run folders copied off, and its
four copies (`l5s-<a>-1`, `l5s-<a>`, `l5s-<b>-1`, `l5s-<b>`) deleted on the user's OK. Sitting 6 (r5) is one store.

## The stores (before each sitting; not batch starts)
Exactly as L5's: set start 1 from the recipe seed `rs1` with the set lines, saved `l5s-<key>-1`; set start 2 on it,
saved `l5s-<key>`; a proof start on the field route. The proof start must boot the single's store **reused**, 80,770
known, 0 left, no second store made, and complete the route; its boot line is that single's **expected boot**. A store
that ends PARTIAL, isn't reused, or whose proof start stops on the route, has no arm: it is noted, and that sitting runs
its other single (with the order below, the missing arm's places become controls). A proof start that stops on the route
while the game runs on is read as p was (L5 amendment 1): the line changes what is on screen and goes to Vampinity.

## Each sitting
Alpha T186 (01.219.028) as installed, base PS5, 13.60, handheld 1x, the warm field route (c4fada64155f). Every start
restores its whole cache first (`--warm-copy`): controls from ws2, s from `l5-s`, each single from its own `l5s-<key>`.
The control env is byte-identical to L5's (and RT's).

**Sittings 1-5, two singles a and b:** 32 starts, 16 controls, 4 of a, 4 of b, 8 of s, in L5's order with m as a and r
as b:

`C s C a C b C s C b C s C s C a s C b C a C s C a C s C s C b C`

Mean places 16.5 for each; each half holds 2 a, 2 b and 4 s; it starts and ends on a control. About 6.9 h.

**Sitting 6, r5 alone:** the same order with b's four places taken out: 28 starts, 16 controls, 4 of a (r5), 8 of s:

`C s C a C C s C C s C s C a s C C a C s C a C s C s C C`

Mean places 14.5 for each (checked). About 6.0 h.

## What counts
As L5's, each line read with "single" for "arm":
- A control: the ws2 boot (3 own, TPC 4), completed and eligible. An s start: `l5-s`'s boot (1 own, TPC 1). A single's
  start: its own expected boot, exactly, and completed.
- **Proof the single took:** heap.log's `EDEN_ENV` echo of its line in every control and in no start of that single.
- Fewer than 6 s starts count: the singles are held, s starts rerun first. Fewer than 13 eligible controls: rerun
  controls first, or the sitting is called short.
- A start without the whole-cache restore, or FAST, doesn't count and is rerun at the end; a hang stops the runner and
  is rerun at the end; a crash in a single is a result and isn't rerun. A route stop in a single while the controls
  around it complete is a result (changes what is on screen); in a control or in every start it doesn't count.
- After a stop mid-sitting, the rest runs in order, reruns at the end. After a console restart, wait about 2 h first.

## Numbers and calls
The seven of L5 (the six of every field batch and the after-black window). Each single is called **against its own
sitting's s** (4 against 6-8), two-sided permutation, **p < 0.01 on any of the seven**; against the controls is printed
beside it, reported, not tested. s against the controls is reported each sitting (L5 called it quiet).
- **Moved:** a crash in a single when neither a control nor s crashed, or p < 0.01 against s on any of the seven. The
  line **does work on this route**; its direction is read from the numbers (L5's mixes: out was worse). Nothing changes
  in the play settings; no further split (a single is one line).
- **Retries moved, not memory moved:** refusals are the only number that moved and the failed shapes didn't.
- **Quiet:** not moved against s. In SWITCHES.md: "quiet alone (L5S)".
- **Hold** and **Stop** as L5's.

**After all six sittings:** if no m single moves, m's move is the lines together (as L4's five mix moves): it goes to
9b-style "off together" thinking, not to a play change. The same for r.

## Chance
L5's figure: on identical controls a 4-v-8 arm with the seven was called moved on some number in 4.8% of tries. Eleven
singles: about 0.5 false moves expected over the six sittings, and a 40% chance of at least one. A false move costs a
line called "does work" that may not; it never changes the play settings. A single that moves on one number only, near
0.01, is reported as such.

## Expected (written before sitting 1; inferred, not measured)
- **m:** m moved hard on memory. Most likely one or two of m1-m3 (the three cache sizes that go back to larger
  defaults) carry it; m4-m6 quiet more likely than not.
- **r:** r's move was small (0.3 fps, 3 ms). Splitting it in five may leave every single quiet: the move spread over
  lines, or near the bar.
- **s:** quiet against the controls again.

## What this can and can't see
As L5's: the gate load, handheld, the field walk and the minutes after the black, from a warm start of each single's
title-built store. Not the picture, not long or docked play, not a store built in play. Six sittings over six days:
each single is read only against its own sitting's s and controls; sittings aren't pooled.
