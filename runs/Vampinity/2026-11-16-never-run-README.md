# Entry check and never-run switch groups on T193 and T191, 16 to 17 Nov 2026: 54 starts on the load route (runs 1708 to 1803)

Six control starts on T193 (the first entry check, two sittings of three) and 48 starts planned as T193 test lists but run on the T191 binary: a JIT-table pair, five never-run switch batches and one proving start for a house-door route. All handheld, same shader store, all on the scripted load route (field, one big load, a few minutes in the area past the field). 54 run folders (runs 1708 to 1713, 1731 to 1760, 1769 to 1776, 1794 to 1803); 52 counted. Each folder holds the logs as they came off
the console, redacted line by line, with its own `NOTE.md` and `declared.json`.

## Setup

- **Console:** base PS5, resolution 1x, handheld (each folder's `declared.json` says which).
  Writes go to a copy (`EDEN_TEST_DISCARD_SAVE=1`) where the kit set it, never to the owner's save.
- **Builds** are named by the binary each run booted: the boot trace's build date, and the store line's build number (= the eboot's size in bytes) where the log has one. A name like `T128/T129` means one binary that carried both kit names; `untagged (...)` is a binary no note names. Where a kit ran on a later binary than its plan named, the table shows the binary it booted.
- **Env:** `env.txt` in each folder is the full list; `declared.json` lists the run's lines that differ from its kit's
  first control in this set (`arm_lines`). Each folder has its own `NOTE.md`.
- **Logs** are as they came off the console, redacted line by line (the console user number, the save-profile id,
  other titles in config.json, private words); timestamps and numbers are unchanged. Folders hold the files the run
  left: older runs have no `config.json`, and a start that never ran has only its report and result.
- **Counted** = "no" only where the run never reached gameplay or the kit's own read or rule says it is not counted
  or not readable; the reason is in the table and in NOTE.md.
- **"Clean"** is the ending class (script end or time limit, no crash or hang), not a picture judgment.
- **`store_at_boot`** in NOTE.md and `declared.json` is the first store line of the start (older builds print none).
- **Route:** the load route: the field, one big load into the area past the field, then about five minutes there; about 8.5 minutes a start. One exception: the proving start used a house-door route.
- **Builds:** the six entry-check starts booted T193. Every other start booted the T191 binary, although the lists were planned for T193 (the facts line of each start shows the booted build).
- **Mode:** handheld, 1x, frame ahead off, same shader store, the owner's save never used.
- **Controls:** CB = play settings v4.0 plus two test lines (the save discard and the fault log), nothing else; one control opens and one closes each never-run batch.
- **Entry check (gate):** 3 control starts a sitting, read for hang reports, memory waits, black at the load and time under 1 fps.
- **JIT-table pair:** A = controls with the JIT memory-table shortcut on, C = EDEN_JIT_TABLE=0, three starts a side, interleaved.
- **Never-run groups (two starts an arm, order mirrored):** M01 = EDEN_DESCRIPTOR_START_DIV=8 + EDEN_UP_COLD_HINT_GATE=1 + EDEN_UP_L1520_WORDS_POOL=1 + EDEN_UP_L1520_WORDS_POOL_MIB=16 + EDEN_NX2_AREA_EVICT_GUARD=1; M02 = EDEN_NX2_MEMORY_GB=10; M03 = EDEN_UP_VMA_BLOCK_MIB=8; M04 = EDEN_NX2_TC_SUPERSEDED=1 + EDEN_NX2_ASTC_DECODE_BACKOFF=1; M05 = EDEN_UP_TC_STALE_AGE=120 + EDEN_UP_STAGING_STEPS=1; M07 = EDEN_NX2_TC_PAST_CRITICAL=1 + EDEN_UP_RT_OOM_SKIP=1; M08 = EDEN_UP_REFUSAL_FASTOUT=8; M09 = EDEN_UP_OOT_TEXTURE_POOL_X2=1; M11 = EDEN_UP_MOVIE_SAFE=2 + RADV_PS5_GS_COMPUTE_SINKS=1; G01 = EDEN_UP_BACKX=1 + EDEN_UP_L1585_STATE_BLOCKS=1 + EDEN_NX2_RADV_STREAM_COPY=1; G02 = EDEN_UP_DEFER_PROTECT=1 + EDEN_UP_DMA_UNWRITTEN_FAST=1; G03 = EDEN_UP_HOT_PAGES=1; G04 = EDEN_UP_L1436_ENGINE_TRACKED=1 + EDEN_UP_L1094_DMACLEAR=1; G05 = EDEN_UP_L1094_LIST_WORDS=1 + EDEN_UP_REPORT_NO_ALLOC=1; G06 = EDEN_UP_L1515_QUERY_CHEAP=1 + EDEN_UP_BACKX_DRAW=1; G08 = EDEN_UP_EXACT_EMPTY_SUBMITS=1.
- **Measures:** black at the load, stall at the load, longest memory wait, longest frozen picture in the first walk after the load, fps before and after the load, time lost in hitches, worst frame, flashes, hang reports.
- **Builds in this batch:** T191, T193.

## The runs

"How it ended" is the runner's ending and the app seconds (`result.json`). "Result" is the short form of each
folder's `NOTE.md` result line.

| run | kit | arm | build | console | route | how it ended | result | counted |
|---|---|---|---|---|---|---|---|---|
| 1708 | gate193 | CB (control), sitting 1, start 1 | T193 | handheld | load route | script end (519 s) | hang report at the load | yes |
| 1709 | gate193 | CB (control), sitting 1, start 2 | T193 | handheld | load route | script end (523 s) | clean | yes |
| 1710 | gate193 | CB (control), sitting 1, start 3 | T193 | handheld | load route | script end (525 s) | clean | yes |
| 1711 | gate193 | CB (control), sitting 2, start 1 | T193 | handheld | load route | script end (536 s) | clean | yes |
| 1712 | gate193 | CB (control), sitting 2, start 2 | T193 | handheld | load route | script end (511 s) | clean | yes |
| 1713 | gate193 | CB (control), sitting 2, start 3 | T193 | handheld | load route | script end (512 s) | hang report at the load | yes |
| 1731 | list193-n1 | CB (control) | T191 | handheld | load route | script end (509 s) | clean | yes |
| 1732 | list193-n1 | NA (group M01, five switches) | T191 | handheld | load route | script end (509 s) | no harm seen | yes |
| 1733 | list193-n1 | NB (group M02, EDEN_NX2_MEMORY_GB=10) | T191 | handheld | load route | restart (358 s) | app dropped to its home screen | no: The game never reached its first screen with this switch, so the start is not counted as a measure (it is the finding that the switch is harmful). |
| 1734 | jit-table | A (control, table on) | T191 | handheld | load route | script end (515 s) | clean | yes |
| 1735 | jit-table | C (EDEN_JIT_TABLE=0) | T191 | handheld | load route | script end (514 s) | no fps change | yes |
| 1736 | jit-table | C (EDEN_JIT_TABLE=0) | T191 | handheld | load route | script end (529 s) | no fps change | yes |
| 1737 | jit-table | A (control, table on) | T191 | handheld | load route | script end (512 s) | clean | yes |
| 1738 | jit-table | A (control, table on) | T191 | handheld | load route | script end (536 s) | clean | yes |
| 1739 | jit-table | C (EDEN_JIT_TABLE=0) | T191 | handheld | load route | script end (516 s) | one hang report | yes |
| 1740 | list193-n2 | CB (control) | T191 | handheld | load route | script end (507 s) | clean | yes |
| 1741 | list193-n2 | NA (group M05, two switches) | T191 | handheld | load route | script end (507 s) | no harm seen | yes |
| 1742 | list193-n2 | NB (group M07, two switches) | T191 | handheld | load route | script end (522 s) | no sign it acted | yes |
| 1743 | list193-n2 | ND (group M08, EDEN_UP_REFUSAL_FASTOUT=8) | T191 | handheld | load route | script end (534 s) | long load | yes |
| 1744 | list193-n2 | NE (group M09, EDEN_UP_OOT_TEXTURE_POOL_X2=1) | T191 | handheld | load route | script end (517 s) | short freezes | yes |
| 1745 | list193-n2 | NE (group M09, EDEN_UP_OOT_TEXTURE_POOL_X2=1) | T191 | handheld | load route | script end (516 s) | shortest load of the set | yes |
| 1746 | list193-n2 | ND (group M08, EDEN_UP_REFUSAL_FASTOUT=8) | T191 | handheld | load route | script end (513 s) | long load, one hang report | yes |
| 1747 | list193-n2 | NB (group M07, two switches) | T191 | handheld | load route | script end (512 s) | no sign it acted | yes |
| 1748 | list193-n2 | NA (group M05, two switches) | T191 | handheld | load route | script end (516 s) | no harm seen | yes |
| 1749 | list193-n2 | CB (control) | T191 | handheld | load route | script end (512 s) | clean | yes |
| 1750 | list193-n3 | CB (control) | T191 | handheld | load route | script end (520 s) | clean | yes |
| 1751 | list193-n3 | NA (group M11, two switches) | T191 | handheld | load route | script end (514 s) | longer load, no trace | yes |
| 1752 | list193-n3 | NB (group G01, three switches) | T191 | handheld | load route | script end (508 s) | no harm seen | yes |
| 1753 | list193-n3 | ND (group G02, two switches) | T191 | handheld | load route | script end (524 s) | no harm seen | yes |
| 1754 | list193-n3 | NE (group G03, EDEN_UP_HOT_PAGES=1) | T191 | handheld | load route | script end (512 s) | no harm seen | yes |
| 1755 | list193-n3 | NE (group G03, EDEN_UP_HOT_PAGES=1) | T191 | handheld | load route | script end (522 s) | no harm seen | yes |
| 1756 | list193-n3 | ND (group G02, two switches) | T191 | handheld | load route | script end (522 s) | short load | yes |
| 1757 | list193-n3 | NB (group G01, three switches) | T191 | handheld | load route | script end (527 s) | no harm seen | yes |
| 1758 | list193-n3 | NA (group M11, two switches) | T191 | handheld | load route | script end (512 s) | longest load of the set | yes |
| 1759 | list193-n3 | CB (control) | T191 | handheld | load route | script end (514 s) | clean | yes |
| 1760 | door-proof | CB (control), proving start for the house-door route | T191 | handheld | house-door route | script stopped (476 s) | route check missed | no: A proving start for a route: its door check did not recognise the prompt, so the measure after the door never ran. |
| 1769 | n1-rerun | CB (control) | T191 | handheld | load route | script end (513 s) | clean | yes |
| 1770 | n1-rerun | NA (group M01, five switches) | T191 | handheld | load route | script end (517 s) | no sign | yes |
| 1771 | n1-rerun | ND (group M03, EDEN_UP_VMA_BLOCK_MIB=8) | T191 | handheld | load route | script end (537 s) | no sign | yes |
| 1772 | n1-rerun | NE (group M04, two switches) | T191 | handheld | load route | script end (510 s) | shorter load | yes |
| 1773 | n1-rerun | NE (group M04, two switches) | T191 | handheld | load route | script end (511 s) | shortest load of the batch | yes |
| 1774 | n1-rerun | ND (group M03, EDEN_UP_VMA_BLOCK_MIB=8) | T191 | handheld | load route | script end (512 s) | no sign | yes |
| 1775 | n1-rerun | NA (group M01, five switches) | T191 | handheld | load route | script end (508 s) | poor start | yes |
| 1776 | n1-rerun | CB (control) | T191 | handheld | load route | script end (508 s) | closing control, poor | yes |
| 1794 | n4 | CB (control) | T191 | handheld | load route | script end (516 s) | clean | yes |
| 1795 | n4 | NA (group G04, two switches) | T191 | handheld | load route | script end (525 s) | no sign | yes |
| 1796 | n4 | NB (group G05, two switches) | T191 | handheld | load route | script end (525 s) | one very long frame | yes |
| 1797 | n4 | ND (group G06, EDEN_UP_L1515_QUERY_CHEAP=1 + EDEN_UP_BACKX_DRAW=1) | T191 | handheld | load route | script end (514 s) | best start of the ten | yes |
| 1798 | n4 | NE (group G08, EDEN_UP_EXACT_EMPTY_SUBMITS=1) | T191 | handheld | load route | script end (520 s) | as poor as a control | yes |
| 1799 | n4 | NE (group G08, EDEN_UP_EXACT_EMPTY_SUBMITS=1) | T191 | handheld | load route | script end (537 s) | good start | yes |
| 1800 | n4 | ND (group G06, EDEN_UP_L1515_QUERY_CHEAP=1 + EDEN_UP_BACKX_DRAW=1) | T191 | handheld | load route | script end (518 s) | ordinary load, fewer hitches | yes |
| 1801 | n4 | NB (group G05, two switches) | T191 | handheld | load route | script end (528 s) | one very long frame | yes |
| 1802 | n4 | NA (group G04, two switches) | T191 | handheld | load route | script end (521 s) | one hang report | yes |
| 1803 | n4 | CB (control) | T191 | handheld | load route | script end (532 s) | closing control, worst start | yes |

## What each kit tested, and what it showed

**Entry check on T193 (runs 1708 to 1713).** Both sittings failed the first check on one rule: any line from the hang watch stops it. Two of the six starts printed one report each (a single memory wait of 5.1 s and 6.4 s at the load); the other four had longest waits of 2.1 to 4.6 s. Black at the load was 24.1 to 43.4 s and time under 1 fps 5.5 to 20.1 s. A desk read found that T191 prints the same report: the rule that prints it (one wait of 5 s or more) is unchanged, 1 of 20 earlier T191 control starts on this route printed one, and 3 of 56 starts on this route over all arms. Two reports in 6 against 1 in 20 can be chance (about 1 in 8). T193's longest single wait was higher in the median (4.1 s against 2.3 s) but not against T191 starts of the same sitting; build and timing are mixed. Verdict: chance and a too-strict rule fit best; a real slowdown is not ruled out. The stopping rule was relaxed afterwards (one report in one start became a hint, not a stop).

**JIT-table pair on T191 (runs 1734 to 1739).** With the shortcut off, fps before the load was 19.4 against 19.75 and after the load 13.4 against 13.8 (about 0.3 to 0.4 fps, inside the start-to-start spread, in all three pairs). Black at the load was 28, 40, 36 s with the table on and 41, 28, 34 s with it off. The app showed the switch took (page-reuse counter from about 337,000 groups to 0). Read: no difference shown; no support for building a fast-memory path from this route, which runs at 14 to 20 fps where the processor is probably not the limit.

**Never-run groups, first batches (runs 1731 to 1759).** By the rule fixed before the run (both starts better or worse than both controls on black and on the first-walk freeze) the read says no difference shown for all eight groups of the second and third batches. Looking at more measures afterwards: M02 is harmful (the game cannot start with it: it faulted on unmapped memory, retried once and the app fell back to its home screen at 358 s; one start, plus an independent report of a hang at load). M09 is a hint of gain (both starts froze for only 116 and 108 ms against 280 to 1670 ms in the controls; one start had no stall and a 17.4 s black), but two starts only. M08 is a hint of harm (black 37.0 and 43.3 s, above every control read so far). M11 had two long loads (37.1 and 52.9 s) but neither switch printed a line, so it most likely tested nothing on this route, as did M07 for one of its switches. The "63 dead switches" warning of the queue tool was a false alarm: all were read by the T191 source and present in the binary. The other groups showed no harm and no gain. The load itself is the big random factor: black ran 17 to 53 s across all starts and 27 to 36 s in the five controls.

**Proving start for the house-door route (run 1760).** The walk reached the door and the prompt was on screen, but the image check could not recognise it (14 of 100 against 85), so the script gave up at line 148. The cause was the check, not the walk; a new check cut from this run scored 99 to 100 on every frame with the prompt and at most 72 without. It was not tried on the console in this batch.

**Batch n1 rerun (runs 1769 to 1776).** M02 left out. M04 was the best arm: black at the load 19.3 and 17.4 s against 23.0 and 26.3 s for the controls, almost no memory wait (0 and 83 ms against 2.1 and 6.2 s), worst frame 2.3 and 2.9 s against 4.3 and 9.5 s, and no time under 2 fps. Its first switch deleted 2,750 and 3,403 images; the second left no trace. M03 and M01: no sign. The last two starts (an M01 start and the closing control) were the worst on hitches, so "better than both controls" is weaker than it sounds. This whole batch ran better than earlier ones (controls black 23.0 and 26.3 s against 27 to 36 s earlier), so each batch's own controls are the yardstick. Hint of gain, two starts only.

**Batch n4 (runs 1794 to 1803).** G06 was a hint of gain: both starts beat both controls on the first-walk freeze (192 and 331 ms against 2.17 and 5.97 s), on time lost in hitches (4.5 and 8.0 s against 11.9 and 30.0 s) and on mean fps (16.1 and 15.3 against 14.6 and 14.4). Half of that was one start; the closing control was again the worst start of the batch, and a later pair (see the 18 Nov kit) weakened this hint. G05 was a weak hint of harm (one very long frame of 12.5 and 11.4 s at the load, 15.2 and 24.3 s lost in hitches, but shorter stalls than the controls). G04 and G08: no sign (G04 had one hang report; G08 skipped 32,768 empty flushes with no visible effect). No start crashed or dropped out; fps after the load did not move for any arm (13.5 to 13.9).

## What it does not show

- That any switch is safe or useful beyond this route: two starts an arm on one handheld route with one big load, logs and video only.
- Docked full resolution, play longer than about ten minutes, later areas, movies, the pause menu, or moments where memory really runs out.
- Anything about T193 with a switch set: the T193 starts here are unset controls only.
- Hints are leads, not verdicts: the control starts differ from each other by almost as much as the arms differ from them, and the closing control was often the worst start of a batch.

## Where the verdicts come from

The entry check has a desk read of the hang reports with a census of 82 starts; the never-run batches, the JIT-table pair, the n1 rerun, n4 and the proving start each have a first desk read (a second check was not done for the first three batches). The numbers are from those reads and the logs. One run is no verdict; where a read survives, the words above are the kit's own, read against
a rule written before its starts.
