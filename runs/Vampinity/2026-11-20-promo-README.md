# Promotion kit, 20 Nov 2026: park wait and the keep reserve on v4.0b, docked, on T201 (runs 2145 to 2165)

One docked kit on the T201 build, play settings v4.0b plus two test lines, scripted route from the field through the big load to the area past the field. 21 starts: 5 controls, 6 park wait, 6 park wait plus keep, 4 keep alone. 21 run folders (runs 2145 to 2165); 21 counted. Each folder holds the logs as they came off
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
- **Route:** the same script in every start: field walk, the big load, standing in the area past the field, end about 300 s after the load starts.
- **Kit:** five parts: entry (1 control), p1 (P PK K PK P DC), p2 (PK P K P PK DC), p3 (P PK K PK P DC) and p4 (K, DC). The first and the last start are controls.
- **Arms:** DC is the control (v4.0b plus two test lines). P is DC plus park wait. K is DC plus the three keep lines (the keep reserve for lost waits). PK is both. Docked, 1x, build T201, store reused (78735 pipelines) in all 21.
- **Question:** is park wait worth adding to the play settings, and is it safe with the keep reserve? Only this kit's own 5 controls are used for comparison.
- **Builds in this batch:** T201.

## The runs

"How it ended" is the runner's ending and the app seconds (`result.json`). "Result" is the short form of each
folder's `NOTE.md` result line.

| run | kit | arm | build | console | route | how it ended | result | counted |
|---|---|---|---|---|---|---|---|---|
| 2145 | promo | DC (control: v4.0b plus the two test lines) | T201 | docked | standard | script end (536 s) | control, clean | yes |
| 2146 | promo | P (control + park wait: the memory-wait path parks instead of spinning) | T201 | docked | standard | script end (504 s) | P, capture fault inside | yes |
| 2147 | promo | PK (control + park wait + the three keep lines) | T201 | docked | standard | script end (506 s) | PK, faster field | yes |
| 2148 | promo | K (control + the three keep lines: keep reserve for lost waits) | T201 | docked | standard | script end (511 s) | K, long black | yes |
| 2149 | promo | PK (control + park wait + the three keep lines) | T201 | docked | standard | script end (504 s) | PK, faster field | yes |
| 2150 | promo | P (control + park wait: the memory-wait path parks instead of spinning) | T201 | docked | standard | script end (505 s) | P, faster field | yes |
| 2151 | promo | DC (control: v4.0b plus the two test lines) | T201 | docked | standard | script end (511 s) | control, clean | yes |
| 2152 | promo | PK (control + park wait + the three keep lines) | T201 | docked | standard | script end (501 s) | PK, faster field | yes |
| 2153 | promo | P (control + park wait: the memory-wait path parks instead of spinning) | T201 | docked | standard | script end (505 s) | P, faster field | yes |
| 2154 | promo | K (control + the three keep lines: keep reserve for lost waits) | T201 | docked | standard | script end (506 s) | K, same as control | yes |
| 2155 | promo | P (control + park wait: the memory-wait path parks instead of spinning) | T201 | docked | standard | script end (513 s) | P, faster field | yes |
| 2156 | promo | PK (control + park wait + the three keep lines) | T201 | docked | standard | script end (505 s) | PK, faster field | yes |
| 2157 | promo | DC (control: v4.0b plus the two test lines) | T201 | docked | standard | script end (519 s) | control, weakest after load | yes |
| 2158 | promo | P (control + park wait: the memory-wait path parks instead of spinning) | T201 | docked | standard | script end (504 s) | P, faster field | yes |
| 2159 | promo | PK (control + park wait + the three keep lines) | T201 | docked | standard | script end (506 s) | PK, faster field | yes |
| 2160 | promo | K (control + the three keep lines: keep reserve for lost waits) | T201 | docked | standard | script end (529 s) | K, same as control | yes |
| 2161 | promo | PK (control + park wait + the three keep lines) | T201 | docked | standard | script end (503 s) | PK, 5.7 s held picture | yes |
| 2162 | promo | P (control + park wait: the memory-wait path parks instead of spinning) | T201 | docked | standard | script end (505 s) | P, odd 5.3 s black | yes |
| 2163 | promo | DC (control: v4.0b plus the two test lines) | T201 | docked | standard | script end (511 s) | control, clean | yes |
| 2164 | promo | K (control + the three keep lines: keep reserve for lost waits) | T201 | docked | standard | script end (512 s) | K, same as control | yes |
| 2165 | promo | DC (control: v4.0b plus the two test lines) | T201 | docked | standard | script end (536 s) | control, 5.2 s held picture | yes |

## What each kit tested, and what it showed

**Speed.** Park wait is faster, on screen and on the counter. Field walk, new pictures a second from the recording: P 21.55 to 21.79, PK 20.98 to 21.74, DC 18.47 to 18.83, about +3.0 a second (+16 %). After the load: P 13.41 to 14.90, PK 13.91 to 15.45, DC 12.77 to 13.40 (P3 13.41 ties the first control). Last minute: P 14.72 to 16.13, PK 14.53 to 16.28, DC 11.55 to 14.00. In the field and in the last minute every P and PK start is above every control; with 6 against 5 this cannot be shown stronger. Keep alone (K) is the same as the controls (field 18.48 to 18.89, after 12.86 to 13.31).

**Safety.** 21 of 21 starts ended script_end, none crashed, 0 lost waits, 0 last tries, 0 rescues, so park wait did not bring lost waits back on v4.0b (0 of 12 still leaves a rate up to about a quarter open). Frames of 1 s or more after load+150: P 3 of 6, PK 3 of 6, DC 2 of 5; over 5 s only PK (5.7 s) and one control (5.2 s). No Hang watch report after the load in any start; all 5 events sit at load+23 to +32, inside the black.

**Leads, not held.** The black at the load may be a few seconds longer with park wait (medians P 35.3 s, PK 34.0 s, DC 30.6 s; the keep-only start run2148 also has 41.8 s). Park wait alone may bring more memory waits of 1 s or more (P 18, 23, 30, 8, 17, 8 against DC 7, 12, 8, 5, 9). The long wait at app exit came in 2 of 10 keep starts and 0 of 11 others, a hint. The keep reserve never acted (0 last tries in 21); it only held its reserve.

**Broken pictures.** The pop detector found full-screen broken pictures mid play in 4 park or keep starts and no control, but by eye control run2157 has one too, so no arm difference can be read.

## What it does not show

- Whether it holds on the owner's play build: everything here is T201.
- The keep reserve's benefit: it never acted (0 last tries in 21).
- A second load, a stand past about 5 minutes, indoors, a later area, handheld, long play.
- Broken pictures by arm: the detector undercounts, and the 21 starts were not read frame by frame.
- A capture fault in run2146 (another HDMI source on screen for about 35 s) means its after count and flash count are less sure.
- The cards mark every start as not counted (an after-load stall of 10 s or more).

## Where the verdicts come from

The kit's own read of the day and a second, sceptical recount from the raw run logs, which confirmed the numbers and made three small fixes; where they differed the second is used. One run is no verdict; the words above are each kit's own, read against a rule written before
its starts.
