# Batch C regrouped, 19 to 20 Nov 2026: 42 starts with one to four test switches on T197M, handheld (runs 2080 to 2121)

42 planned starts on T197M, handheld, the same shader store, the short stand route from the field to the area past the field: 15 control starts (CB0 to CB14) and mixes of one to four test switches, in 15 chunks of two or three starts. Each start ran once. 42 run folders (runs 2080 to 2121); 41 counted. Each folder holds the logs as they came off
the console, redacted line by line, with its own `NOTE.md` and `declared.json`.

## Setup

- **Console:** base PS5, firmware 12.40, resolution 1x, handheld (each folder's `declared.json` says which).
  Writes go to a copy (`EDEN_TEST_DISCARD_SAVE=1`), never to the save.
- **Builds** are named from the store line's build number (= the eboot's size in bytes) and the boot trace's build date.
- **Env:** `env.txt` in each folder is the full list; `declared.json` lists the run's lines that differ from its kit's
  control (`arm_lines`). Each folder has its own `NOTE.md`.
- **Logs** are as they came off the console, redacted line by line (the console user number, the save-profile id,
  other titles in config.json, private words); timestamps and numbers are unchanged.
- **Counted** = "no" only where the run never reached gameplay or the kit's own read or rule says it is not counted
  or not readable; the reason is in the table and in NOTE.md.
- **"Clean"** is the ending class (script end or time limit, no crash or hang), not a picture judgment.
- **`store_at_boot`** in NOTE.md and `declared.json` is the first store line of the start.
- **Route:** field to the area past the field, short stand variant, about 7.5 min a start, ending 200 s after the load.
- **Build:** T197M, handheld, same shader store in all 42 starts.
- **Controls:** CB0 (first start after the install, not counted) and CB1 to CB14, no test switch. Every arm differs from CB0 only by its own switch lines.
- **Mixes:** C1 = WA+CE+LP, C2 = FB+XO+KG+UR, C3 = EF+BW+GW, SC = staging cap alone, EA = L1810+L949, LA = L949 alone, C4 = L1055+L1218, M1 = CE+UR, M2 = BW+LP+KG, M3 = WA+GW+XO. Two or three starts of each, a, b, c.
- **Switch names:** WA EDEN_NX2_PAGE_RANGE_WALK_AHEAD=1, CE EDEN_UP_L1731_CAN_EVICT=1, LP EDEN_UP_LIST_PARK=1, UR EDEN_UP_UPLOAD_RUNS=1, KG EDEN_UP_TC_KEEP_GPU_FRAMES=300, XO EDEN_UP_JIT_X64_OPT=1, FB EDEN_UP_FB_SKIP_NO_MEMORY=1, GW EDEN_UP_GC_WRITEBACK_SKIP=1, BW EDEN_UP_BOUNDED_BUILD_WAIT_MS=8, EF EDEN_NX2_END_FAIL_SOFT=1, SC EDEN_UP_STAGING_CAP_MIB=64, L949 EDEN_UP_L949_ACQUIRE=1, L1810 EDEN_UP_L1810_EQUAL_ACQUIRE=1, L1055 EDEN_UP_L1055_LIST_FETCH=1, L1218 EDEN_UP_L1218=1.
- **Measures:** field fps (median of the 5 s lines at app 130 to 190 s), back to 12 fps (seconds from the load), frames in 190 s, seconds under 1 fps, longest memory wait.
- **Builds in this batch:** T197M.

## The runs

"How it ended" is the runner's ending and the app seconds (`result.json`). "Result" is the short form of each
folder's `NOTE.md` result line.

| run | kit | arm | build | console | route | how it ended | result | counted |
|---|---|---|---|---|---|---|---|---|
| 2080 | batch-c | CB0 (control, no test switch), chunk g00 | T197M | handheld | short stand | script end (414 s) | first start, not counted | no: First start after the install, a throwaway control; the read does not count it. |
| 2081 | batch-c | C1a (mix C1: WA+CE+LP, page walk ahead, cheap evict test, list park), chunk g01 | T197M | handheld | short stand | script end (423 s) | ran as set | yes |
| 2082 | batch-c | C2a (mix C2: FB+XO+KG+UR, framebuffer skip, JIT x64 options, keep GPU frames 300, upload runs), chunk g01 | T197M | handheld | short stand | script end (411 s) | ran as set | yes |
| 2083 | batch-c | CB1 (control, no test switch), chunk g01 | T197M | handheld | short stand | script end (406 s) | control | yes |
| 2084 | batch-c | CB2 (control, no test switch), chunk g02 | T197M | handheld | short stand | script end (422 s) | control | yes |
| 2085 | batch-c | C3a (mix C3: EF+BW+GW, end fail soft, bounded build wait 8, write-back skip), chunk g02 | T197M | handheld | short stand | script end (415 s) | ran as set | yes |
| 2086 | batch-c | SCa (mix SC: SC, staging cap 64), chunk g02 | T197M | handheld | short stand | script end (434 s) | slower after the load | yes |
| 2087 | batch-c | EAa (mix EA: L1810+L949, two numbered patch switches (L1810, L949)), chunk g03 | T197M | handheld | short stand | script end (413 s) | ran as set | yes |
| 2088 | batch-c | CB3 (control, no test switch), chunk g03 | T197M | handheld | short stand | script end (415 s) | control | yes |
| 2089 | batch-c | LAa (mix LA: L949, one numbered patch switch (L949)), chunk g03 | T197M | handheld | short stand | script end (409 s) | ran as set | yes |
| 2090 | batch-c | C4a (mix C4: L1055+L1218, two numbered patch switches (L1055, L1218)), chunk g04 | T197M | handheld | short stand | script end (406 s) | ran as set | yes |
| 2091 | batch-c | LAb (mix LA: L949, one numbered patch switch (L949)), chunk g04 | T197M | handheld | short stand | script end (416 s) | ran as set | yes |
| 2092 | batch-c | CB4 (control, no test switch), chunk g04 | T197M | handheld | short stand | script end (428 s) | control | yes |
| 2093 | batch-c | CB5 (control, no test switch), chunk g05 | T197M | handheld | short stand | script end (414 s) | control | yes |
| 2094 | batch-c | EAb (mix EA: L1810+L949, two numbered patch switches (L1810, L949)), chunk g05 | T197M | handheld | short stand | script end (411 s) | ran as set | yes |
| 2095 | batch-c | SCb (mix SC: SC, staging cap 64), chunk g05 | T197M | handheld | short stand | script end (407 s) | slower after the load | yes |
| 2096 | batch-c | C3b (mix C3: EF+BW+GW, end fail soft, bounded build wait 8, write-back skip), chunk g06 | T197M | handheld | short stand | script end (409 s) | ran as set | yes |
| 2097 | batch-c | CB6 (control, no test switch), chunk g06 | T197M | handheld | short stand | script end (408 s) | control | yes |
| 2098 | batch-c | C2b (mix C2: FB+XO+KG+UR, framebuffer skip, JIT x64 options, keep GPU frames 300, upload runs), chunk g06 | T197M | handheld | short stand | script end (410 s) | ran as set | yes |
| 2099 | batch-c | C1b (mix C1: WA+CE+LP, page walk ahead, cheap evict test, list park), chunk g07 | T197M | handheld | short stand | script end (426 s) | ran as set | yes |
| 2100 | batch-c | C4b (mix C4: L1055+L1218, two numbered patch switches (L1055, L1218)), chunk g07 | T197M | handheld | short stand | script end (419 s) | ran as set | yes |
| 2101 | batch-c | CB7 (control, no test switch), chunk g07 | T197M | handheld | short stand | script end (408 s) | control | yes |
| 2102 | batch-c | CB8 (control, no test switch), chunk g08 | T197M | handheld | short stand | script end (426 s) | control | yes |
| 2103 | batch-c | C2c (mix C2: FB+XO+KG+UR, framebuffer skip, JIT x64 options, keep GPU frames 300, upload runs), chunk g08 | T197M | handheld | short stand | script end (404 s) | ran as set | yes |
| 2104 | batch-c | C3c (mix C3: EF+BW+GW, end fail soft, bounded build wait 8, write-back skip), chunk g08 | T197M | handheld | short stand | script end (416 s) | ran as set | yes |
| 2105 | batch-c | C1c (mix C1: WA+CE+LP, page walk ahead, cheap evict test, list park), chunk g09 | T197M | handheld | short stand | script end (410 s) | Hang watch event | yes |
| 2106 | batch-c | CB9 (control, no test switch), chunk g09 | T197M | handheld | short stand | script end (416 s) | control | yes |
| 2107 | batch-c | SCc (mix SC: SC, staging cap 64), chunk g09 | T197M | handheld | short stand | script end (408 s) | slower after the load | yes |
| 2108 | batch-c | EAc (mix EA: L1810+L949, two numbered patch switches (L1810, L949)), chunk g10 | T197M | handheld | short stand | script end (412 s) | ran as set | yes |
| 2109 | batch-c | LAc (mix LA: L949, one numbered patch switch (L949)), chunk g10 | T197M | handheld | short stand | script end (409 s) | ran as set | yes |
| 2110 | batch-c | CB10 (control, no test switch), chunk g10 | T197M | handheld | short stand | script end (406 s) | control | yes |
| 2111 | batch-c | CB11 (control, no test switch), chunk g11 | T197M | handheld | short stand | script end (415 s) | Hang watch event | yes |
| 2112 | batch-c | C4c (mix C4: L1055+L1218, two numbered patch switches (L1055, L1218)), chunk g11 | T197M | handheld | short stand | script end (405 s) | ran as set | yes |
| 2113 | batch-c | M1a (mix M1: CE+UR, cheap evict test, upload runs), chunk g12 | T197M | handheld | short stand | script end (427 s) | ran as set | yes |
| 2114 | batch-c | CB12 (control, no test switch), chunk g12 | T197M | handheld | short stand | script end (404 s) | control | yes |
| 2115 | batch-c | M2a (mix M2: BW+LP+KG, bounded build wait 8, list park, keep GPU frames 300), chunk g12 | T197M | handheld | short stand | script end (415 s) | ran as set | yes |
| 2116 | batch-c | M3a (mix M3: WA+GW+XO, page walk ahead, write-back skip, JIT x64 options), chunk g13 | T197M | handheld | short stand | script end (412 s) | Hang watch event | yes |
| 2117 | batch-c | M1b (mix M1: CE+UR, cheap evict test, upload runs), chunk g13 | T197M | handheld | short stand | script end (418 s) | Hang watch event | yes |
| 2118 | batch-c | CB13 (control, no test switch), chunk g13 | T197M | handheld | short stand | script end (410 s) | control | yes |
| 2119 | batch-c | CB14 (control, no test switch), chunk g14 | T197M | handheld | short stand | script end (409 s) | control | yes |
| 2120 | batch-c | M2b (mix M2: BW+LP+KG, bounded build wait 8, list park, keep GPU frames 300), chunk g14 | T197M | handheld | short stand | script end (409 s) | ran as set | yes |
| 2121 | batch-c | M3b (mix M3: WA+GW+XO, page walk ahead, write-back skip, JIT x64 options), chunk g14 | T197M | handheld | short stand | script end (411 s) | Hang watch event | yes |

## What each kit tested, and what it showed

All 42 starts ran to script end, once each, as planned. None crashed, hung, lost a memory wait or fired a guard. The 14 counted controls spread wide: field 17.85 to 18.70 fps (mean 18.30), back to 12 fps 40 to 89 s, frames 2501 to 3115, 6.4 to 29.0 s under 1 fps, longest wait 2130 to 4591 ms. The first start, CB0, had a 6638 ms wait with no switch, so long waits happen in the base too.

No switch changed the field speed: every start sits inside 17.95 to 18.70 fps, and the controls could show a change of about 0.32 to 0.38 fps. No switch shows a gain. The starts that looked better (C4c, M1a, M2a, EAb, C2b) were ordinary in their partner starts, and C2a's 0.0 s under 1 fps is a gap in the measure (a 13.3 s gap between 5 s lines), not a gain.

Leads only, each on two or three starts that do not repeat cleanly: GW (the two biggest stalls at the late memory spot, load+161 s, are both GW starts: C3a 3.6 s and M3a 8.8 s, where controls wait up to 2.2 s), WA (one load-time event, C1c, 9.4 s waits and a Hang watch event; it ran first in its chunk, as did M3a), and SC (slower after the load in 3 of 3, but its own counters show only 6 to 8 ms of waiting and all three ran third; a weak lead).

Which switches acted: CE, UR, XO, GW and SC printed count lines; KG in 4 of 5 starts; WA, LP, L949, L1055 and L1218 only print that they are set, so their work was not counted; BW, FB and EF never fired and L1810 prints nothing, so those four are not really tested.

## What it does not show

- That any switch is safe or useful beyond this route: logs only, two or three starts a mix, one short route, handheld.
- Anything about the pictures (flashes, missing or stale draws): the clips were not read in this read.
- Docked mode, play longer than 7.5 min, or the memory low point over 20 min.
- Switches that only print that they are set (WA, LP, L949, L1055, L1218) or never fired (BW, FB, EF, L1810): they are set, not shown to work.
- A verdict on WA, GW or SC: each needs a start of its own beside controls.

## Where the verdicts come from

The kit's own table of every start and a second, sceptical read that re-measured every start from the raw logs and re-checked each switch proof line; the second read wins where they differ. One run is no verdict; the words above are each kit's own, read against a rule written before
its starts.
