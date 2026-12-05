# Batch DG, amendment 3: three control reruns, in one sitting with I1's rerun (2026-12-04, before start 17)

The rules (`BATCH-DG-RULES.md`, sha1 e77a8ba06aab) need 10 eligible controls. After the second sitting
(`auto-20261203-200511-dg-04-16-03`) there are 9: three controls crashed during the clean seed's load (runM1DG-03-C2,
-05-C4, -11-C9; SIGSEGV at 0x0000001004000020 on the pipeline builder or GPUBack, about 350 s in, the largest free block
at 9-22 MiB). The rules' choice is "rerun controls, or the batch is called short". The user chose the rerun (4 Dec).

What changes:
1. **Starts 17, 18 and 19 are controls** (runM1DG-17-C13, -18-C14, -19-C15), made by the kit's `extra` from the same
   control env, route and rules. One per crashed control; at 25% crashes a control, three give about a 98% chance of at
   least one more eligible control.
2. **The crashed three stay in the batch as starts that don't count** (as eligible controls). Their crashes are read
   with the survival line and the census, as every crash is. A crash in a rerun is read the same way, and the batch is
   read with whatever is eligible after it; with fewer than 10 it is called short, with no further rerun.
3. **The sitting:** the three reruns first, from cs1 with the 90 s freeze limit (amendment 1) given per start, then
   I1's rerun from ws2 at 30 s (I1 amendment 2). The runner restores each start's own copy (plan key `warm_copy`).
   The sitting starts only after the console has been up at least two hours (I1's gate misses after a restart, 3 Dec;
   why a restart does that is still open). A start that misses the gate doesn't count, as before.
4. **The sitting check** reads three sittings now: 1-2, 4-16 and 3, 17-19.

Unchanged: the arm, the proofs, the numbers, the calls and the read. The preview of 4 Dec (g's loads in the controls'
upper half, p 0.50 on 9 controls) was computed after the second sitting and is not the call.
