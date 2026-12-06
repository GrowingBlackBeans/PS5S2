# T201 ports kit, 20 Nov 2026: three upstream ports, one switch each, against shared controls on T201 (runs 2122 to 2144)

One docked day on the T201 build (three upstream ports joined, each off unless its switch is set), play settings v4.0b plus two test lines, scripted route from the field through the big load to the area past the field. 23 starts: 11 controls and 4 starts of each port. 23 run folders (runs 2122 to 2144); 23 counted. Each folder holds the logs as they came off
the console, redacted line by line, with its own `NOTE.md` and `declared.json`.

## Setup

- **Console:** base PS5, firmware 12.40, resolution 1x, docked (each folder's `declared.json` says which).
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
- **Route:** the same script in every start: walk in the field (about 75 s), the big load, about 120 s standing in the area past the field, a 6 s walk, standing, end about 300 s after the load starts.
- **Kit:** five parts in one run order: entry (3 controls), h-1 (1 H start), h-2 (3 controls, 3 H), ct-1 (3 controls, 2 C, 2 T) and ct-2 (3 controls, 2 C, 2 T). Every port start stands next to a control, never more than two port starts in a row.
- **Arms:** DC is the control (play settings v4.0b plus the two test lines). H, C and T are the control plus one port switch each. Docked, 1x, build T201, every start with the same shader store (78735 pipelines reused).
- **Reading rule:** each port start is judged against the controls of its own part, never the 11 pooled, because the controls drift over the day (after fps 11.65 to 12.81 in the entry, 12.28 to 13.12 in h-2, 13.25 to 13.43 in ct-1).
- **Builds in this batch:** T201.

## The runs

"How it ended" is the runner's ending and the app seconds (`result.json`). "Result" is the short form of each
folder's `NOTE.md` result line.

| run | kit | arm | build | console | route | how it ended | result | counted |
|---|---|---|---|---|---|---|---|---|
| 2122 | t201 | DC (control: v4.0b plus the two test lines, no port switch) | T201 | docked | standard | script end (527 s) | control, clean | yes |
| 2123 | t201 | DC (control: v4.0b plus the two test lines, no port switch) | T201 | docked | standard | script end (509 s) | control, clean | yes |
| 2124 | t201 | DC (control: v4.0b plus the two test lines, no port switch) | T201 | docked | standard | script end (519 s) | control, worst of the day | yes |
| 2125 | t201 | H (control + the heap tidy-up port: the game's texture heap tidy-up may start at most once a second) | T201 | docked | standard | script end (522 s) | H, applied, no clear effect | yes |
| 2126 | t201 | DC (control: v4.0b plus the two test lines, no port switch) | T201 | docked | standard | script end (513 s) | control, clean | yes |
| 2127 | t201 | H (control + the heap tidy-up port: the game's texture heap tidy-up may start at most once a second) | T201 | docked | standard | script end (526 s) | H, applied, no clear effect | yes |
| 2128 | t201 | DC (control: v4.0b plus the two test lines, no port switch) | T201 | docked | standard | script end (521 s) | control, clean | yes |
| 2129 | t201 | H (control + the heap tidy-up port: the game's texture heap tidy-up may start at most once a second) | T201 | docked | standard | script end (525 s) | H, applied, no clear effect | yes |
| 2130 | t201 | DC (control: v4.0b plus the two test lines, no port switch) | T201 | docked | standard | script end (513 s) | control, clean | yes |
| 2131 | t201 | H (control + the heap tidy-up port: the game's texture heap tidy-up may start at most once a second) | T201 | docked | standard | script end (509 s) | H, applied, no clear effect | yes |
| 2132 | t201 | DC (control: v4.0b plus the two test lines, no port switch) | T201 | docked | standard | script end (513 s) | control, clean | yes |
| 2133 | t201 | C (control + the claim-first port: each batch of the GPU's own cached writes leaves the GPU-written ranges before any is applied) | T201 | docked | standard | script end (511 s) | C, no GPU-written ranges, possible cost | yes |
| 2134 | t201 | T (control + the buffer back-trims port: less work per draw on the binding thread) | T201 | docked | standard | script end (523 s) | T, lower after fence | yes |
| 2135 | t201 | DC (control: v4.0b plus the two test lines, no port switch) | T201 | docked | standard | script end (517 s) | control, clean | yes |
| 2136 | t201 | T (control + the buffer back-trims port: less work per draw on the binding thread) | T201 | docked | standard | script end (515 s) | T, lower after fence | yes |
| 2137 | t201 | C (control + the claim-first port: each batch of the GPU's own cached writes leaves the GPU-written ranges before any is applied) | T201 | docked | standard | script end (513 s) | C, no GPU-written ranges, possible cost | yes |
| 2138 | t201 | DC (control: v4.0b plus the two test lines, no port switch) | T201 | docked | standard | script end (528 s) | control, clean | yes |
| 2139 | t201 | C (control + the claim-first port: each batch of the GPU's own cached writes leaves the GPU-written ranges before any is applied) | T201 | docked | standard | script end (516 s) | C, no GPU-written ranges, possible cost | yes |
| 2140 | t201 | T (control + the buffer back-trims port: less work per draw on the binding thread) | T201 | docked | standard | script end (514 s) | T, lower after fence | yes |
| 2141 | t201 | DC (control: v4.0b plus the two test lines, no port switch) | T201 | docked | standard | script end (520 s) | control, clean | yes |
| 2142 | t201 | T (control + the buffer back-trims port: less work per draw on the binding thread) | T201 | docked | standard | script end (532 s) | T, mixed, walk hitch | yes |
| 2143 | t201 | C (control + the claim-first port: each batch of the GPU's own cached writes leaves the GPU-written ranges before any is applied) | T201 | docked | standard | script end (510 s) | C, no GPU-written ranges, possible cost | yes |
| 2144 | t201 | DC (control: v4.0b plus the two test lines, no port switch) | T201 | docked | standard | script end (522 s) | control, clean | yes |

## What each kit tested, and what it showed

**Heap tidy-up port (H, 4 starts).** It applied in 4 of 4 (one apply line per load, no skip line) and held the store. Speed and fence were the same as h-2's controls: field 18.4 to 18.7 fps against 18.6 to 18.9, after-load fps 13.09 to 13.32 against 12.28 to 13.12, after-load fence 58.6 to 59.3 ms against 58.5 to 59.3. One small lead, back thread idle 486 to 491 ms a second against 481 to 484, is one of about 15 measures. Whether the tidy-up ran less often is not visible (it has no count line). The small edge on after fps rests mostly on the weak control run2130.

**Claim-first port (C, 4 starts).** The switch took and the count lines ran, but every line of every start shows 0 ranges on GPU-written data. The protective path never fired on this route, so no benefit can be read, and the gate marks all four C starts as testing nothing. What they could see is the cost of the claim work. After fps is below every control of its own part in 4 of 4 (12.92 and 13.23 against 13.25 to 13.43 in ct-1, 12.81 and 13.25 against 13.30 and 13.39 in ct-2), but clearly so only in two starts (gaps to the nearest control 0.33, 0.02, 0.49 and 0.05 fps), so it reads as a possible small cost, not the same in every start. Two C starts and one control show a Hang watch event at the end of the black of the load.

**Buffer back-trims port (T, 4 starts).** All three trims acted in every start. The one lead of the day: after-load fence (5 s median) 57.0 to 57.8 ms in 4 of 4, below every control (58.3 to 59.2), and within each part too, about 0.9 ms a frame. Field fps 18.8 to 19.1 is at or above every control of its part. Against it: the frame-weighted fence does not separate, after fps is mixed (13.19 to 13.61), and the back thread idle time did not move (469 to 494 against 475 to 497), which is the gain the port predicts. It is a lead, not a gain.

**Across the kit.** 23 of 23 starts ended script_end, none crashed or hung, 0 lost waits, no heap failure in play. A frame of 560 ms or more at the short walk appeared in 7 of 12 port starts and in 1 of 11 controls (run2124, 6.9 s); it is in all three ports, which change unrelated code, so it is kept as an open lead. The long wait at app exit came once in an H start and once in a control.

## What it does not show

- Whether any port is a gain: no port is a play-settings candidate from this kit. T is the only one worth more starts.
- The claim-first port's benefit: its protective path did not fire on this route.
- Broken geometry or stale pictures: the clips were not read for this write-up.
- Any place but the field and the area past it, a second load, play past about 5 minutes, handheld.
- A verdict on the walk hitch: it sits in all three ports and in an older build, and is one of many measures.
- The cards mark every start as not counted (an after-load stall of 10 s or more), so the flash counts are rough.

## Where the verdicts come from

The kit's own read of the day (every number recounted from the run folders) and a second, sceptical read that recounted it again and corrected the wording of several leads; where they differed the second read is used. One run is no verdict; the words above are each kit's own, read against a rule written before
its starts.
