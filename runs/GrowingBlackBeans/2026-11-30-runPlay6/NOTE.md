# runPlay6 (30 Nov): hand play with LP1 on, about 74 minutes, the memory wall in play

Play, not a measured start: one session, alpha T186 01.219.028 as installed, handheld, the warm store reused, the
control's settings without its test lines plus LP1's three switches (env.txt says so in its header). **A different
session from `2026-11-21-runPlay6`**, which used the same name on 21 Nov (43 min, runPlay5's settings).

- The main session is these files (about 4,430 s of log). An earlier launch of about 5 min isn't packed.
- **The memory wall, by the logs:** the largest free block stayed near 700 MiB for 45 minutes, fell under 50 MiB at
  about 46 minutes, mostly stayed under 100 from then on, and first reached 0 at about 60. The GPU side was refused
  255 times. The guest's share of the pool ranged from 172 to 6,422 MiB.
- No crash report in the logs. 10 VMA dumps were written on the console during play; they aren't packed.
- It's the one logged hour of the memory wall in play we have; the emulation primer (1 Dec) draws on it.
