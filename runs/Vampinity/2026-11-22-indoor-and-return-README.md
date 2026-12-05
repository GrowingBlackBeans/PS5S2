# The indoor talk (N2) and the second big load (N5), 22 Nov 2026, T191 with play settings v4.0b (runs 2325 to 2334)

Two route kits on the play build T191 with play settings v4.0b, docked: N2, the indoor talk (E starts walk up to a person and press nothing, T starts press Talk), and N5, the second big load (out of the town, back to the gate and into the town again). 10 run folders (runs 2325 to 2334); 8 counted. Each folder holds the logs as they came off
the console, redacted line by line, with its own `NOTE.md` and `declared.json`.

## Setup

- **Console:** base PS5, firmware 12.40, resolution 1x, docked. Writes go to a copy (`EDEN_TEST_DISCARD_SAVE=1`),
  never to the save.
- **Builds** are named from the store line's build number (= the eboot's size in bytes) and the boot trace's build date.
- **Env:** `env.txt` in each folder is the full list; `declared.json` lists the run's lines that differ from its kit's
  control (`arm_lines`). Each folder has its own `NOTE.md`.
- **Logs** are as they came off the console, redacted line by line (the console user number, the save-profile id,
  other titles in config.json, private words); timestamps and numbers are unchanged.
- **Counted** = "no" only where the run never reached gameplay or the kit's own read or rule says it is not counted
  or not readable; the reason is in the table and in NOTE.md.
- **"Clean"** is the ending class (script end or time limit, no crash or hang), not a picture judgment: nobody has
  looked at these kits' pictures by eye yet.
- **`store_at_boot`** in NOTE.md and `declared.json` is the first store line of the start.
- **N2 routes:** the field walk, the big load into the town, the town walk to a door (a look, then a re-look with
  the door fix), inside, the walk up to a person until the Talk prompt shows, then a 300 s stand. E makes no press;
  T makes the talk presses. Order E1 T1 E2 T2 E3 T3; all six have the same env (no control arm).
- **N5 route:** the standard route to the town, then back out through the arch, the load back out to the field, about
  a minute in the field, back to the gate by minimap steering, the second big load into the town and a 120 s stand.
  Four plain starts S1 to S4.
- **Env:** play settings v4.0b + `EDEN_TEST_DISCARD_SAVE=1` + `EDEN_UP_FAULT_LOG=1` in all ten.
- **Crash classes:** class **B** = the test script's own picture read (an 8,294,400 byte, 1920 x 1080 picture buffer)
  found no memory on GPUBack and the app stopped (a test-tool end, not something a player meets); class **G** = a
  game-side SIGSEGV in generated code.
- **Store:** every start reused prep_5093ab9e (78,740 pipelines).
- **Builds in this batch:** T191.

## The runs

"How it ended" is the runner's ending and the app seconds (`result.json`). "Result" is the short form of each
folder's `NOTE.md` result line.

| run | kit | arm | build | route | how it ended | result | counted |
|---|---|---|---|---|---|---|---|
| 2325 | n2 | E1 (no talk press) | T191 | indoor talk, E | script end (891 s) | crawl indoors, then back | yes |
| 2326 | n2 | T1 (talk presses) | T191 | indoor talk, T | crash (527 s) | crawl indoors, then crash (class G) | yes |
| 2327 | n2 | E2 (no talk press) | T191 | indoor talk, E | crash (545 s) | crawl indoors, back, then crash (class B) | yes |
| 2328 | n2 | T2 (talk presses) | T191 | indoor talk, T | crash (504 s) | crawl indoors, then crash (class B) | yes |
| 2329 | n2 | E3 (no talk press) | T191 | indoor talk, E | crash (469 s) | crawl indoors, then crash (class B) | yes |
| 2330 | n2 | T3 (talk presses) | T191 | indoor talk, T | crash (484 s) | crawl indoors, then crash (class B) | yes |
| 2331 | n5 | S1 (plain) | T191 | return, second load | script end (827 s) | clean; second load held | yes |
| 2332 | n5 | S2 (plain) | T191 | return, second load | script end (838 s) | clean; second load held | yes |
| 2333 | n5 | S3 (plain) | T191 | return, second load | script stopped (636 s) | route miss before the second load | no: route miss: the first steering line back to the gate never saw the minimap arrow, so the start never reached the second big load and gives no result on the kit's question |
| 2334 | n5 | S4 (plain) | T191 | return, second load | script stopped (629 s) | route miss before the second load | no: route miss: the first steering line back to the gate never saw the minimap arrow, so the start never reached the second big load and gives no result on the kit's question |

## What each kit tested, and what it showed

**N2, 22 Nov: does the talk press start the indoor slowdown?** All six got indoors and to the Talk prompt (the door
fix worked 6 of 6). **The slowdown starts in the room, before any press, in 6 of 6:** free graphics memory in one piece
first fell to 1 MiB or less 7 to 25 s before the Talk mark, and the first frame of 1 s or more came 9 to 13 s before it
in five starts. The rule's count (3 or more 10 s windows under 2 fps in the stand) gives E 0 of 3 and T 2 of 3, so its
word is **"only T crawls", a lead**. The second read: leave out the window each crash cuts short and T is 1 of 3,
which is "neither, repeat"; that the talk keeps the slowdown going is not shown. What N2 does show: after the Talk
mark the T starts stayed down, and the two E starts that lived (E1, E2) came back to 11 to 25 fps about 10 s after it.

**5 of 6 crashed after the inside mark.** E2, T2, E3 and T3 are class B, the test script's picture buffer refused on
GPUBack while its dialogue look was open: in T2 and E3 the 8,294,400 byte request is named; in E2 and T3 the size was
not logged (same stack, very likely the same). T1 is class G, the game: a SIGSEGV on CPUCore_2 in generated code about
a second after five game threads lost their memory waits, 46 s after the first press, at 2 MiB free.

**N5, 22 Nov: does the second big load hold docked?** **Held in 2 of 2 that reached it.** In S1 and S2 the second load
was shorter and lighter than the first in the same start: black about 17 s against 28 to 33 s, back to 12 fps after
32 to 36 s against 73 to 93 s, no frame of 5 s or more, almost no memory waits, though only 22 to 32 MiB was free in
total before it. S3 and S4 were back in the field, but the first steering line back to the gate saw the minimap arrow
in 0 of 80 looks and the script stopped: route misses, not a result about the load. The arrow is plain in their
videos; why the app missed it is open. No crash of any class in any of the four. Two second loads are events, not a
rate.

## What it does not show

- Whether the talk itself keeps the indoor slowdown going (T was seen only 12 to 46 s past its mark before the
  crashes).
- How the game would do indoors without the test script's picture reads (four of the five crashes are those reads).
- That the second big load is safe: two loads, about 10 minutes in, docked, from the test save.
- Why S3 and S4 missed the gate; handheld; long sessions. Nothing here changes a play setting.

## Where the verdicts come from

Each kit's read of 22 Nov (its own reader, the crash reports named on T191's symbols, the stills and videos)
with a second, sceptical read (where the reads differed, the second read wins). One run is no verdict; the words above are each kit's own, read against a rule written before its
starts.
