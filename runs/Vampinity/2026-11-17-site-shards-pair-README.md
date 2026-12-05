# Site shards pair of 17 Nov 2026 (runs 1784 to 1787)

Four scripted starts, handheld: two controls and two with `EDEN_UP_JIT_SITE_SHARDS=1` as the only change. The line is waveydude's. This was a speed check on my field route, two starts a side. It did not test what he reported the line for, the crash at the town load.

## Setup

- **Build:** T191 (eboot sha16 `c7a41ac1c9207bdf`, boot trace `01.219.028 (Nov 15 2026 20:47:19)`), base PS5, firmware 12.40.
- **Settings:** play settings v4.0 plus two test lines (`EDEN_TEST_DISCARD_SAVE=1`, `EDEN_UP_FAULT_LOG=1`). The SH starts add `EDEN_UP_JIT_SITE_SHARDS=1` and nothing else. Handheld, 1x.
- **Store:** warm, `prep_5093ab9e reused (78735 pipelines)` in all four.
- **Route:** the field route, the same `script.txt` as the park wait pair of the same day. A save in the field, walked by minimap steering to the gate, the load into the next area, then about 300 s there with one short walk.
- **Order:** CB1 SH1 SH2 CB2, each a fresh start of the app.

## The runs

| run | arm | how it ended | field fps | after the load fps |
|---|---|---|---|---|
| 1784 | CB1, control | script done | 19.48 | 12.67 |
| 1785 | SH1, site shards | script done | 19.10 | 13.99 |
| 1786 | SH2, site shards | script done | 19.06 | 13.10 |
| 1787 | CB2, control | script done | 19.56 | 13.44 |

The fps is the app's own counter (the `nx2:vi2 5 s` lines), counted with the same rule and the same two windows as in the park wait note: field = 8 s after the field shows to the load mark, after the load = 100 s after the load mark to the script's end.

## What the pair showed

- No difference in speed that two starts a side can see. In the field the two SH starts read 0.4 lower than the two controls. After the load the sides overlap.
- The switch was on in both SH starts and in no control. Each SH log names it in 45 and 47 lines. No control log names it.
- All four ran to the script's end, no crash file, no memory wait lost.
- CB2, a control, has one hang watch report 26 s into the load and then went on.
- SH1, SH2 and CB2 each log a guest abort (`Userspace PANIC!`) 24 to 29 s after the script's end, while the app was being closed. It is on both sides.

## What it does not show

- Whether the line helps against a crash at the big load. waveydude reported it for the large request it splits up there. This pair read speed only: no start crashed on either side, and I did not read the request sizes. That test is still open on my side.
- Anything under about 1 fps. The controls alone are 0.1 apart in the field and 0.8 apart after the load.
- The fps numbers above were counted from these packed logs while packing. They agree with my first read of 17 Nov to 0.1. The load figures and flash counts of that first read were not checked a second time, so they are not in this note.

## Files

The same eleven files per run as in the park wait pair, packed the same way (`tools/stk/pack_run.py` through my wrapper, `run.json` format 1, a `declared.json` next to it). No video and no pictures.

The `derived` block in each `run.json` is the shared scorer's own reading of the logs. Its fps figures use its own windows, not the two above, and I did not check them. My bench's automatic figures are in `report.txt` and `result.json`, also not checked. Neither is where the numbers of this note come from.
