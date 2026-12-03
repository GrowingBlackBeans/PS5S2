# runPlay6-lp1 (3 Dec): hand play with LP1 on, about 61 minutes, the env checked

Play, not a measured start: one session, alpha T186 01.219.028 as installed, handheld, the warm store reused, the
control's settings without its test lines plus LP1's three switches (env.txt says so in its header; the env file is
the one written for runPlay6 on 30 Nov). **This is the LP1 play that `2026-11-30-runPlay6` (#56) was meant to be:** that
play ran a batch control env from a copy of the app on a USB stick, so LP1 was never on in it.

- **The env that ran is this one:** heap.log echoes all 172 of env.txt's lines and nothing else, LP1's three among them
  (`NX2_TC_SUPERSEDED`, `UP_DRAIN_TO_POOL`, `UP_L1639_PARK_WAIT`), and no `EDEN_TEST_` line. The saves were real: no
  `EDEN_TEST_DISCARD_SAVE` warning (the 30 Nov log has one at 22 s). The console's mount log wasn't brought back, so
  the env echo is the evidence for which app folder ran.
- The main session is these files (about 3,660 s of log). An earlier launch of about 3 minutes isn't packed.
- **Memory, by the logs:** the largest free block held at 875-954 MiB from about 12 to 36 minutes, dipped to 249-352
  MiB from 36 to 54, and first reached 0 at about 58 minutes; the worst frame of the session, 3.1 s, came in the same
  minutes, and the block was back to 146 MiB at the end. 34 of 748 readings were under 16 MiB. The GPU side was refused
  13 times (refusal lines in stderr).
- Against the 30 Nov play (control settings, 74 minutes: 255 refusals, 192 readings under 16 MiB, frames of 7-9 s
  after an hour): two plays, one each, in different places, so these are figures, not a verdict on LP1.
- The log ends at about 3,660 s without the game's quit lines; there is no crash report. 15 VMA dumps in the console's
  logs folder belong to earlier processes; they aren't packed.
