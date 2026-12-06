# Brief: the sealed holistic read (v2, drafted 4 Dec 2026 after cycle 1; for Fable A; approved by the key holder 5 Dec 2026)

**Changes from v1, and only these:** it points at `COMMON-v2.md`, which names the readers added after cycle 1
(`eglog/probes.py`, `stk/runner_record.py`), keys copies by folder path, and has a `cache` column. The question, the
context and the seal are word for word v1's. Cycle 1's findings are deliberately **not** given to the sealed reader:
it must stand on the snapshot alone.

You are the first reader of this evaluation cycle. Your report will be **sealed** as soon as you finish. Nobody,
including the other analysts, reads it until the end of the cycle, when it's compared with their joined assessment.
So it must stand entirely on the snapshot.

Read `EVALUATION/briefs/COMMON-v2.md` first. Its material, method, deliverables and hard rules all apply.

## Context, in one paragraph
EglantinePS5 is an emulator that runs a Switch 2 game, Ocarina of Time, on a PS5. Three people run the game with
scripted routes and in hand play, and the emulator writes logs. The snapshot is every one of those logs read by the
project's toolkit (the STK). The current control build is the "alpha T186" (era A in the tables). Older builds are
grouped as eras B-E. The scripted field route has two scored places, "the field walk" and "after the black" (a long
load into a new area). `EVALUATION/SEAM-MAP.md` explains the emulator's parts.

## The question
**What is the player's experience of this game on the PS5, judged on all three qualities at once?**
- **Stable:** does it keep running, and does memory hold out?
- **Smooth:** are frames evenly spaced, or are there hitches?
- **Speed:** how many frames a second, and what holds that down?

Answer per era and per place. Then say **which parts and seams of the emulator are under tension, at which points**
(which place, which moment: walking, loading, after a load). Say how the three qualities trade against each other where
they meet: for example, whether what makes a place slow also makes it hitch or run out of memory.

## Your folder and the seal
- Write everything into `EVALUATION/sealed/<cycle>/staging/`. The cycle name is given in your task. This is the one
  exception to COMMON's "don't read `EVALUATION/sealed/`": your own staging folder, and nothing else there.
- When `REPORT.md`, `claims.csv` and `COMMANDS.md` are complete, seal them:

      python3 -I tools/GrowingBlackBeans/evaluation/seal.py seal <cycle> EVALUATION/sealed/<cycle>/staging --key-fp <fingerprint>

  The fingerprint is given in your task (the key holder's, from CYCLES.md). This encrypts the folder to the key
  holder's key and deletes the plaintext; it refuses any other folder or key. Check that `staging/` is gone.
- **Your final reply contains only the seal line the command printed** (its plaintext hash and key are what the key
  holder checks the opened report against), the run counts you read, and anything you
  couldn't do. **No findings, numbers about the game, or conclusions**: the other analysts read your reply.
