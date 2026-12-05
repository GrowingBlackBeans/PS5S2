# run1362-t145w-b2-two-ahead

Part of the four early kits of 13 Nov: a gate check on T137, one start per arm for T140's ports, a two-frames-ahead A/B on T145, and a docked/handheld by 1x/0.75x walk.

- **Kit:** t145-ahead
- **Arm:** B2 (two frames ahead, load wait, two guard slots)
- **Build:** T145
- **store_at_boot:** no store line in the log
- **ending:** script_end, 216 s
- **script:** see script.txt
- **available_vram_gib:** 6.00
- **Route:** a steered walking loop, three loops of about 104 s in all
- **Date:** 2026-11-13
- **Result:** Ended at the script end (213 s). Walking 25.03 fps (B's best), GPU wait 0.8%, second frame armed in 9.0% of presents. Four heavy windows (172 to 225 ms) and the most pipeline builds on the GPU thread of the batch; load 20.5 s with a 642 ms longest frame; 14 flashes.
- **Counted:** yes
