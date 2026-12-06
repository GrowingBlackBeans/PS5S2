# Brief: the sealed holistic read (v1, 4 Dec 2026; for Fable A)

**Approved by the key holder (GrowingBlackBeans), 4 Dec 2026, as written.** Frozen: a change means a new version.

You are the first reader of this evaluation cycle. Your report will be **sealed** as soon as you finish. Nobody,
including the other analysts, reads it until the end of the cycle, when it's compared with their joined assessment.
So it must stand entirely on the snapshot.

Read `EVALUATION/briefs/COMMON-v1.md` first. Its material, method, deliverables and hard rules all apply.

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

  This encrypts the folder to the key holder's key and deletes the plaintext. Check that `staging/` is gone.
- **Your final reply contains only the seal line the command printed,** the run counts you read, and anything you
  couldn't do. **No findings, numbers about the game, or conclusions**: the other analysts read your reply.
