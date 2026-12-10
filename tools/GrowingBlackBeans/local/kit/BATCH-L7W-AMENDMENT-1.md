# Batch L7W, amendment 1: every arm has a proof line (1 Dec 2026, about 14:25 UTC, before start 1)

The rules (`BATCH-L7W-RULES.md`, sha1 01f5e7c8dbf5) say the boot's JIT lines go "to stdout, which our logs don't
keep", so the import's env check is the only proof. **That's wrong.** `headless/main.cpp` line 517 reopens stdout as
`heap.log`, which every start copies back. A control's heap.log holds both lines:

    EDEN_JIT_CODEGEN free_moves=1 r13=1 plain_ordered=0 fcmp_adc=1 light_dmb=0 checkbit_flags=1 page_reuse=1
    EDEN_JIT_TABLE direct=1

So each arm now has its own proof, read by the kit (`H:` = heap.log, added for this amendment):
- in every start but arm X's, X's line reads `=1`;
- in arm X's starts, X's line reads `=0` (the off value seen, not just the line missing).

A start that fails either doesn't count, as with any proof line. The proof shows the setting took, not that the code
acted, so each arm's best quiet verdict stays "removed, no harm seen". Nothing else changes: arms, order, numbers and
calls as frozen. No start has run and no folder's env changes (the folders carry the rules' sha1, unchanged).

The same reading explains run993's "lost" pair-probe output (the primer's backlog): `EDEN_UP_CPU_PAIR_PROBE` also
prints to stdout, so its lines are in that run's heap.log, if it was kept.

Checked: L4B's read is byte-identical after the kit edit; `check L7W` OK, 36 folders; a control reads "right env" as
a control and is refused as arm a. Copy of the kit before L7W: `batch_kit.before-l7w.py`.
