# run1258-h1-door-wall-hle-reply-retry

One new-game start of the T134 kits (docked): a switch arm or control on the house-door memory wall, or a start of the white-flash fix test.

- **Kit:** t134-doorwall
- **Arm:** H1 (file-reply buffer with out-of-memory retry: EDEN_UP_HLE_REPLY_BUFFER=1 and EDEN_UP_HLE_OOM_RETRY=1)
- **Build:** T132/T134
- **store_at_boot:** no store line in the log
- **ending:** script_end, 603 s
- **script:** zelda-first-start-watch-wait.txt
- **available_vram_gib:** 6.00
- **Route:** new-game route with the long opening played out, through the house door into the town
- **Date:** 2026-11-12
- **Result:** Ran to script end (603 s) and passed the door with 0 new compiles. The reply buffer was active (about 97,000 allocations saved, 892 KiB held); the retry caught 0 requests. No verdict, since the control passes too.
- **Counted:** yes
