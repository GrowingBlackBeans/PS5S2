# TEX_SHARE alone, 5 Dec 2026: three starts on, three off, on the field-load route (runs 2584 to 2589)

> **Base: OFF the control's base (MEASURING.md §1a).** Every start ran on T191bsqW (01.219.028, Dec 3 2026 20:18:17)
> with the v4.0d play env (the control env + 7 play lines), not on the alpha T186 + the control env. The numbers hold for
> that build only: this informs, but it can't close a roadmap item, settle a switch or count toward phase 4. TEX_SHARE is
> redone only if a decision needs it. See docs/Vampinity/BASE-CHECK-2026-12-10.md.

Six scripted starts in one kit (l6dtex), alternating off and on: off1, on1, off2, on2, off3, on3. Each run folder holds
the logs as they came off the console, redacted line by line (the console user number, the save-profile id, other
titles in config.json, private words); timestamps and numbers are unchanged. Each folder has its own `NOTE.md` and
`declared.json`.

## Why

`EDEN_UP_TEX_SHARE` lets images keep up to a set amount of the shared memory (here 2560 MiB) before the texture
collector gives memory back; a refusal or a critical pool still collects. Before this kit it had only ever run mixed
with two other switches (22 Nov, on an older build). This kit runs it alone, on T191bsqW, against its own control.

## The route and the setup

- **Route** (`script.txt`, "short gate walk (lk)"): a field save, walked across the field to the drawbridge, through
  the load into the town, the fade-in at the town gate and a stand there. Cut at **300 s by design**, so the route's
  later screen checks (the shop door, line 153 on) are never reached in any start. That is expected, not a fault.
- **Console:** base PS5, docked, resolution 1x. Writes go to a copy (`EDEN_TEST_DISCARD_SAVE=1`), never to the save.
- **Build:** T191bsqW, diagnostic build 01.219.028 (Dec 3 2026 20:18:17), store build number 84,787,678.
- **Cache:** a test copy of the caches, the same for all six starts. The store line in every start says the store was
  reused (prep_5093ab9e, 78,695 pipelines in the first start, 78,701 in the other five) with no "translate
  differently" line.
- **Env:** `env.txt` in each folder is the full list. The two arms are the same env except for the two ON lines:
  `EDEN_UP_TEX_SHARE=1` and `EDEN_UP_TEX_SHARE_MIB=2560`. The ON starts each log the switch's "images keep" line once;
  the OFF starts log none.

## The runs

"Load black" is the black screen of the load, measured on the recording. "Worst frame" is the highest "worst" value of the
run's 5-second performance lines (the whole 300 s, not only the load). "Refused images" counts the texture cache refusing an image for lack of memory.

| run | arm | how it ended | load black s | worst frame ms | refused images | images max MiB | picture | counted |
|---|---|---|---|---|---|---|---|---|
| 2584 | off1, control | time limit (300 s) | 15.8 | 653 | 0 | - | clean | yes |
| 2585 | on1 | time limit | 16.4 | 701 | 0 | 1,764 | clean | yes |
| 2586 | off2, control | time limit | 15.6 | 614 | 0 | - | clean | yes |
| 2587 | on2 | time limit | 16.0 | 701 | 0 | 1,820 | clean | yes |
| 2588 | off3, control | time limit | 15.8 | 721 | 0 | - | clean | yes |
| 2589 | on3 | time limit | 16.5 | 723 | 0 | 1,773 | clean | yes |

"Clean" means a junk detector over the load and the fade-in found no garbage frame, and all six stills of every start
(four on the field, two after the load) were checked by eye. "Images max" comes from the switch's own memory line, so only the ON starts have it.

## What it showed

- **Off:** load black 15.7 s on average, worst frame 663 ms, 0 refused images, 0 of 3 with junk.
- **On:** load black 16.3 s on average, worst frame 708 ms, 0 refused images, 0 of 3 with junk.
- Every difference is smaller than the kit's bar, fixed before the run (load black 1.0 s, worst frame the larger of
  100 ms and the control's spread, here 108 ms, refused images 1, junk one start of three). So: **no change**.
- With TEX_SHARE on, images peaked at 1,764 to 1,820 MiB, well under the 2560 MiB share, so the share was never the
  limit on this route.
- The control already refuses no images at this load, so there was nothing on this route for the switch to fix.

## What this does NOT show

- Three starts per arm is a screening read, never proof.
- It does not show what TEX_SHARE does on a route where images ARE refused today; that is where it could matter.
- Nothing here changes any play settings.
