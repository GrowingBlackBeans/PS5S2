# run1350-t140w-ls-loop-skip

Part of the four early kits of 13 Nov: a gate check on T137, one start per arm for T140's ports, a two-frames-ahead A/B on T145, and a docked/handheld by 1x/0.75x walk.

- **Kit:** t140-walk
- **Arm:** ls (loop skip on)
- **Build:** T140
- **store_at_boot:** no store line in the log
- **ending:** script_end, 205 s
- **script:** see script.txt
- **available_vram_gib:** 6.00
- **Route:** a steered walking loop, three loops of about 104 s in all
- **Date:** 2026-11-13
- **Result:** Ended at the script end (205 s). Proof and rate lines present; roughly 550,000 to 580,000 writes a second were not sent. Walking 25.61 fps (+0.1 against the control), inside noise. The shorter walk time (98.1 s) comes from the steering path, not the port.
- **Counted:** yes
