# Park wait docked, 6 v 6 in three sittings, 7 to 8 Dec 2026 (pw8d, pw8e, pw8f; runs 2634 to 2646, 2656 to 2668, 2670 to 2675)

Thirty-two scripted starts of box 8d on GBB's phase 4 board, "park wait, docked: 6 against 6". Earlier there were 3 v 3 handheld starts on T191 (17 Nov) and docked starts of park wait only together with another switch (19 Nov), never park wait alone docked. Each run folder holds the logs as they came off the console, redacted line by line (the console user number, the save-profile id, other titles in config.json, private words); timestamps and numbers are unchanged. Each folder has its own `NOTE.md` and `declared.json`.

## The route and the setup

- **Route** (`script.txt`, route-lk-crawl, "short gate walk (lk)"): a field save, walked by minimap steering across Hyrule Field to the drawbridge, the load into Castle Town, then the fade-in at the town gate and a stand there. 300 s.
- **Console:** base PS5, docked, resolution 1x. Writes go to a copy (`EDEN_TEST_DISCARD_SAVE=1`), never to the save. Every start ran on a test copy of the caches; the owner's own caches were set aside and put back after.
- **Cache:** a test copy of the play store prep_5093ab9e, restored once per sitting; the store was kept in every start (gate 0).
- **Builds** (from the store line's build number = the eboot's size, and the boot trace's build date):
  - T191bsqW: T191bsq plus three changes behind switches (`EDEN_UP_W_HEAP_RESERVE_FIX`, `EDEN_UP_AS_UNMAP_ROUNDUP`, `EDEN_UP_PS5_FAST_CLOCK`), 84,787,678 bytes (built Dec 3 2026). Its store is prep_5093ab9e. Installed already; nothing was installed by these kits.
- **Env:** K = play settings v4.0d (v4.0c, which has `EDEN_UP_L1868_PADDED_SQUARE=1`, plus the three W switches) and the two test lines (`EDEN_TEST_DISCARD_SAVE=1`, `EDEN_TEST_BOOT`). P = K plus `EDEN_UP_L1639_PARK_WAIT=1`; P's own start line (`frame fence waits park`) proves it acted. Order in every sitting: K1 (warm-up) P1 K2 P2 K3 P3 K4 P4 K5 P5 K6 P6 K7, so the sittings pool by position.

## The runs

"Field fps median" is over the field walk (from the field screen check plus 10 s to the load mark); "refused images" are images the memory manager refused; "load black" is the town load's black on the recording.

| run | kit | arm | build | how it ended | result | counted |
|---|---|---|---|---|---|---|
| 2634 | pw8d | K1 (warm-up control) | T191bsqW | time limit (307 s) | Store kept (gate 0); town load black 16.7 s; refused images 0; worst frame 741 ms; field fps median 17.9; frames of 5 s or more 0; no junk frames in the town window. | no: K1 is the warm-up start, never counted by design |
| 2635 | pw8d | P1 (park wait on) | T191bsqW | time limit (306 s) | Store kept (gate 0); town load black 15.8 s; refused images 0; worst frame 675 ms; field fps median 20.7; frames of 5 s or more 0; no junk frames in the town window. | yes |
| 2636 | pw8d | K2 (control, v4.0d) | T191bsqW | time limit (305 s) | Store kept (gate 0); town load black 15.9 s; refused images 1; worst frame 982 ms; field fps median 17.6; frames of 5 s or more 0; no junk frames in the town window. | yes |
| 2637 | pw8d | P2 (park wait on) | T191bsqW | time limit (315 s) | Store kept (gate 0); town load black 15.6 s; refused images 0; worst frame 778 ms; field fps median 20.6; frames of 5 s or more 0; no junk frames in the town window. | yes |
| 2638 | pw8d | K3 (control, v4.0d) | T191bsqW | time limit (304 s) | Store kept (gate 0); town load black 16.4 s; refused images 0; worst frame 733 ms; field fps median 18.4; frames of 5 s or more 0; no junk frames in the town window. | yes |
| 2639 | pw8d | P3 (park wait on) | T191bsqW | time limit (307 s) | Store kept (gate 0); town load black 16.9 s; refused images 2; worst frame 696 ms; field fps median 20.4; frames of 5 s or more 0; no junk frames in the town window. | yes |
| 2640 | pw8d | K4 (control, v4.0d) | T191bsqW | time limit (305 s) | Store kept (gate 0); town load black 16.1 s; refused images 2; worst frame 2,429 ms; field fps median 17.9; frames of 5 s or more 0; no junk frames in the town window. | yes |
| 2641 | pw8d | P4 (park wait on) | T191bsqW | time limit (304 s) | Store kept (gate 0); town load black 16.1 s; refused images 1; worst frame 839 ms; field fps median 20.4; frames of 5 s or more 0; no junk frames in the town window. | yes |
| 2642 | pw8d | K5 (control, v4.0d) | T191bsqW | time limit (303 s) | Store kept (gate 0); town load black 17.5 s; refused images 0; worst frame 722 ms; field fps median 18.1; frames of 5 s or more 0; no junk frames in the town window. | yes |
| 2643 | pw8d | P5 (park wait on) | T191bsqW | time limit (304 s) | Store kept (gate 0); town load black 16.2 s; refused images 6; worst frame 1,223 ms; field fps median 20.5; frames of 5 s or more 0; junk: load garbage and a dark dropout in the town window. | yes |
| 2644 | pw8d | K6 (control, v4.0d) | T191bsqW | time limit (303 s) | Store kept (gate 0); town load black 15.5 s; refused images 1; worst frame 726 ms; field fps median 18.0; frames of 5 s or more 0; no junk frames in the town window. | yes |
| 2645 | pw8d | P6 (park wait on) | T191bsqW | time limit (304 s) | Store kept (gate 0); town load black 20.0 s; refused images 11; worst frame 3,438 ms; field fps median 20.5; frames of 5 s or more 0; junk: load garbage in the town window. | yes |
| 2646 | pw8d | K7 (control, v4.0d) | T191bsqW | time limit (303 s) | Store kept (gate 0); town load black 16.5 s; refused images 0; worst frame 754 ms; field fps median 18.2; frames of 5 s or more 0; no junk frames in the town window. | yes |
| 2656 | pw8e | K1 (warm-up control) | T191bsqW | time limit (306 s) | Store kept (gate 0); town load black 16.4 s; refused images 0; worst frame 737 ms; field fps median 18.1; frames of 5 s or more 0; no junk frames in the town window. | no: K1 is the warm-up start, never counted by design |
| 2657 | pw8e | P1 (park wait on) | T191bsqW | time limit (303 s) | Store kept (gate 0); town load black 16.2 s; refused images 0; worst frame 723 ms; field fps median 20.6; frames of 5 s or more 0; no junk frames in the town window. | yes |
| 2658 | pw8e | K2 (control, v4.0d) | T191bsqW | time limit (303 s) | Store kept (gate 0); town load black 15.9 s; refused images 0; worst frame 678 ms; field fps median 18.5; frames of 5 s or more 0; no junk frames in the town window. | yes |
| 2659 | pw8e | P2 (park wait on) | T191bsqW | time limit (305 s) | Store kept (gate 0); town load black 17.1 s; refused images 0; worst frame 702 ms; field fps median 20.6; frames of 5 s or more 0; no junk frames in the town window. | yes |
| 2660 | pw8e | K3 (control, v4.0d) | T191bsqW | time limit (303 s) | Store kept (gate 0); town load black 17.2 s; refused images 0; worst frame 704 ms; field fps median 18.1; frames of 5 s or more 0; no junk frames in the town window. | yes |
| 2661 | pw8e | P3 (park wait on) | T191bsqW | time limit (304 s) | Store kept (gate 0); town load black 16.4 s; refused images 0; worst frame 1,070 ms; field fps median 21.1; frames of 5 s or more 0; no junk frames in the town window. | yes |
| 2662 | pw8e | K4 (control, v4.0d) | T191bsqW | time limit (304 s) | Store kept (gate 0); town load black 15.9 s; refused images 0; worst frame 713 ms; field fps median 18.5; frames of 5 s or more 0; no junk frames in the town window. | yes |
| 2663 | pw8e | P4 (park wait on) | T191bsqW | time limit (302 s) | Store kept (gate 0); town load black 15.7 s; refused images 0; worst frame 713 ms; field fps median 21.2; frames of 5 s or more 0; no junk frames in the town window. | yes |
| 2664 | pw8e | K5 (control, v4.0d) | T191bsqW | time limit (303 s) | Store kept (gate 0); town load black 16.2 s; refused images 0; worst frame 706 ms; field fps median 17.6; frames of 5 s or more 0; no junk frames in the town window. | yes |
| 2665 | pw8e | P5 (park wait on) | T191bsqW | time limit (302 s) | Store kept (gate 0); town load black 16.2 s; refused images 0; worst frame 700 ms; field fps median 20.6; frames of 5 s or more 0; no junk frames in the town window. | yes |
| 2666 | pw8e | K6 (control, v4.0d) | T191bsqW | time limit (302 s) | Store kept (gate 0); town load black 16.1 s; refused images 0; worst frame 695 ms; field fps median 18.3; frames of 5 s or more 0; no junk frames in the town window. | yes |
| 2667 | pw8e | P6 (park wait on) | T191bsqW | time limit (303 s) | Store kept (gate 0); town load black 17.3 s; refused images 2; worst frame 739 ms; field fps median 20.5; frames of 5 s or more 0; no junk frames in the town window. | yes |
| 2668 | pw8e | K7 (control, v4.0d) | T191bsqW | time limit (303 s) | Store kept (gate 0); town load black 15.7 s; refused images 0; worst frame 718 ms; field fps median 18.0; frames of 5 s or more 0; no junk frames in the town window. | yes |
| 2670 | pw8f | K1 (warm-up control) | T191bsqW | time limit (303 s) | Store kept (gate 0); town load black 16.2 s; refused images 0; worst frame 674 ms; field fps median 17.8; frames of 5 s or more 0; no junk frames in the town window. | no: the pw8f sitting was stopped after 6 of 13 starts, so its read is partial and not judged |
| 2671 | pw8f | P1 (park wait on) | T191bsqW | time limit (304 s) | Store kept (gate 0); town load black 18.6 s; refused images 3; worst frame 1,121 ms; field fps median 20.5; frames of 5 s or more 0; no junk frames in the town window. | no: the pw8f sitting was stopped after 6 of 13 starts, so its read is partial and not judged |
| 2672 | pw8f | K2 (control, v4.0d) | T191bsqW | time limit (303 s) | Store kept (gate 0); town load black 15.8 s; refused images 1; worst frame 701 ms; field fps median 18.1; frames of 5 s or more 0; no junk frames in the town window. | no: the pw8f sitting was stopped after 6 of 13 starts, so its read is partial and not judged |
| 2673 | pw8f | P2 (park wait on) | T191bsqW | time limit (304 s) | Store kept (gate 0); town load black 16.0 s; refused images 3; worst frame 1,553 ms; field fps median 20.3; frames of 5 s or more 0; no junk frames in the town window. | no: the pw8f sitting was stopped after 6 of 13 starts, so its read is partial and not judged |
| 2674 | pw8f | K3 (control, v4.0d) | T191bsqW | time limit (306 s) | Store kept (gate 0); town load black 16.1 s; refused images 0; worst frame 720 ms; field fps median 17.7; frames of 5 s or more 0; no junk frames in the town window. | no: the pw8f sitting was stopped after 6 of 13 starts, so its read is partial and not judged |
| 2675 | pw8f | P3 (park wait on) | T191bsqW | time limit (303 s) | Store kept (gate 0); town load black 17.4 s; refused images 1; worst frame 813 ms; field fps median 20.6; frames of 5 s or more 0; no junk frames in the town window. | no: the pw8f sitting was stopped after 6 of 13 starts, so its read is partial and not judged |

32 starts; 24 counted. "Counted" follows each kit's own read: warm-up starts, starts whose store gate was not 0, and stopped or superseded starts are not counted, with the reason.

## What each kit tested, and what it showed

**pw8d (runs 2634 to 2646):** P **LEAD** on field fps: median 20.5 v 18.0 for the six counted controls, every P above every K. But P5 and P6 had 6 and 11 refused images and junk in the town window (load garbage, and on P5 a dark dropout), while every K stayed at 0 to 2 refused images with no junk.

**pw8e (runs 2656 to 2668): the same sitting again, with a memory rule written before it ran.** Per P start, d = its refused images minus the mean of the K starts on either side; a P start costs at d of 3 or more; MEMORY COST at 4 of the 12 pooled P starts. Result: P **LEAD** again (20.8 v 18.2), **0 of 6** P starts cost (NO MEMORY COST SHOWN), no junk in any start. Pooled over pw8d and pw8e: P median 20.6 (12 starts, 20.4 to 21.2) v counted K 18.1 (12, 17.6 to 18.5); every P above every K. pw8d's two spikes stand alone; their cause is not known.

**pw8f (runs 2670 to 2675): a third sitting.** It was stopped after 6 of 13 starts (K1 P1 K2 P2 K3 P3), so its read is partial and not judged. Its rows are in the table as data; none is counted.

## What this does NOT show

- A LEAD in two sittings is not a verdict, and not a settings change: a third full sitting comes first.
- Field fps is read on one route, docked, at 1x.
- What caused pw8d's two refused-image spikes (the boot, the restored test copy, or chance) is not settled.
- Nothing here changes any play settings.
