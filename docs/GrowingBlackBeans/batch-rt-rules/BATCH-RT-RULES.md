# Phase 4, batch RT: the memory report thread alone, a confirm in one sitting, the rules

FROZEN: 2026-12-05 10:23 UTC (5 Dec), on the user's OK, before any folder was made and before start 1. Don't edit: the hash is in
every header. The draft before is `BATCH-RT-RULES.draft.md`. Asked for by Vampinity in the review of #80.

**This is a test, not a removal.** `MEMORY_REPORT_THREAD` stays on in the control and in the play settings whatever RT
finds; the play settings change only through Vampinity.

## Why
Batch 9B's n (the 38 quiet lines off together, #80) showed, outside its six numbers, a frame of about 215 ms in every
5 s window after the black (controls about 94 ms) and play about 0.5 fps slower there. Of every single-arm batch, only
batch C's z (`MEMORY_REPORT_THREAD` out alone, 25 Nov) shows the same, at 216-230 ms. C's rules give the mechanism: with
the line out, "the low-memory burst report and the heap trim run on the GPU thread again". Pinning 9B's stall on this
line leans on C, a different sitting with a different control (play v4.0 with swap ahead 2048). RT takes the line out
alone against today's control, in one sitting, and is the first batch read with the seventh number.

Alpha T186 (01.219.028) as installed, base PS5, 13.60, handheld 1x, the warm field route (c4fada64155f), the whole
cache restored from ws2 before every start (`--warm-copy`). The control env, unchanged: byte-identical to 9B's. 12
starts in one sitting on the runner: 8 controls and 4 of arm z, in this order:

`C z C C z C C z C C z C`

Mean places: C 6.5, z 6.5; never two arm starts in a row. About 2.6 h. Batch B's amendments 2 and 3 apply; a control
cut at the close counts (`CUT_CLOSE_OK`).

## The arm
**z, the memory report thread alone:** `EDEN_MEMORY_REPORT_THREAD=1` unset, so it takes its default: the low-memory burst
report and the heap trim run on the GPU thread (`performance.cpp:933`, from batch C's rules). It is not in the store
list, so every start boots the warm store (80,770 known, 3 own records, Total Pipeline Count 4).

## What counts
- A start: the warm boot, and the env that ran checked against the folder's (the kit's settings check from heap.log's
  echo).
- **Proof that z took:** heap.log's `EDEN_ENV EDEN_MEMORY_REPORT_THREAD=1` echo in every control and in no z start.
- A control: completed and eligible in the scorer. An arm start: completed. **Fewer than 7 eligible controls: rerun
  controls first, or the batch is called short.**
- As every batch since B: a start without the whole-cache restore, or in the FAST state, doesn't count and is rerun at
  the end; a hang stops the runner and is rerun at the end; a crash in the arm is a result and isn't rerun.

## Numbers: the six, and a seventh
The six, as every field batch (scorer 10): graphics refusals to script_end, the largest block at the black, seconds under
16 MiB, the worst frame after the black, load length, field-walk fps. Distinct failed image shapes beside the refusals.

**The seventh (new, from 9B's read):** the median worst frame of the 5 s windows in the scorer's after-the-black window
(70 s after the load's low point to script_done + 10 s, on the app clock; `batch_kit.py` `awin`, through eglog's
`probes.marks`). The six miss a stall that repeats every window after the load: "worst after the black" is the load's
one long frame, and the walk is read before the black.

Reported per start, not tested: fps and back busy in the same window.

## The calls (z against the 8 controls, two-sided permutation)
With 4 against 8, the smallest p is 1/495 one-sided, about 0.004 two-sided.
- **Moved:** a crash in the arm when no control crashed, or p < 0.01 on any of the seven, either direction.
- **Confirmed:** moved on the seventh, z higher. Then 9B's after-the-black stall is this line's, the correction to C's
  read stands, and the line is "moved: keep on".
- **Not confirmed:** the seventh doesn't move. Then 9B's stall needs the line with others; it goes to a split of the 38
  by halves (9B's rules), frozen before its first start.
- **Hold:** fewer than 4 arm starts count and it isn't moved. **Stop:** two crashes in the arm end it.

The kit's identical-controls check on batch C's 12 controls: a move called on some number in 21 of 495 arms with the
six (4.2%), 24 of 495 with the seven (4.8%).

## Expected, written before start 1 (inferred, not measured)
**Confirmed,** with z at about 215-230 ms on the seventh against about 94, and play after the black about 0.5 fps
slower. Batch C's z and 9B's n both showed it in all their starts. The other six numbers: most likely quiet, as in C and
9B.

## What this can and can't see
The gate load on this route, handheld, from a warm start, through the field walk and the minutes after the black. Not
long play (memory wears down there, and the report may fire more or less), docked play, another firmware, or the
picture.
