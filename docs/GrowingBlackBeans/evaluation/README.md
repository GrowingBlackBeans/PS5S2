# The evaluation pipeline and the living report (GrowingBlackBeans, started 4 Dec 2026)

Shared from our local working folder. The tools are in `tools/GrowingBlackBeans/evaluation/` (settings and the
seal key: its README). Paths below like `snapshots/` and `sealed/` are under your own `EVAL_DIR`, which stays local;
`CURRENT.md`, `CYCLES.md` and `DELTAS.md` here are copies of ours (the first two redacted).

**Why it exists.** Every measurement must be understood within the whole analysis, and that whole can't live in a
conversation or in memory. It lives in one folder (`EVAL_DIR`; `EVALUATION/` in the briefs). A new session reads
`CURRENT.md` before saying anything about what the game is doing.

## The living report
| File | What it holds | How it changes |
|---|---|---|
| `CURRENT.md` (a) | The latest results: the holistic assessment, then speed, smooth and stable, each by era and place | Rewritten at the end of every full cycle |
| `CYCLES.md` (b) | One entry per full cycle: what moved in (a), and why (new runs, a tool fix, a method or brief change) | Appended, never edited |
| `DELTAS.md` (c) | One entry per new batch or measurement: how it compares with (a), and whether it changes a claim | Appended, never edited |

Behind them (local only, not in GHB):
- `snapshots/<name>/` holds the data each cycle read, with a manifest (GHB commit, tool hashes, run digests).
- `cycles/<cycle>/` holds every analyst's domain reads, the join and the comparison.
- `sealed/` holds the sealed holistic reads and `SEALS.md`.

## The method files (versioned; change them only with a CYCLES.md entry)
- `SEAM-MAP.md`: which STK number reads which part of the emulator.
- `RUBRIC.md`: how the sealed read and the joined assessment are compared.
- `briefs/`: v1 (used by cycle 1) and v2 (from cycle 2): `COMMON`, `domain-{speed,smooth,stable}`, `join`. The sealed brief
  is `holistic-sealed-v2` from cycle 2 (approved by the key holder, 5 Dec); cycle 1 used `holistic-sealed-v1`.
- `tools/GrowingBlackBeans/evaluation/`: `snapshot.py`, `stk_audit.py`, `seal.py`, and the bookkeeping scripts. Tests
  are in its `tests/`.

## Approvals
- `briefs/holistic-sealed-v1.md`: approved by the key holder (GrowingBlackBeans), 4 Dec 2026, as written. One-line change
  approved 5 Dec: the seal command takes `--key-fp` (#67's seal.py refuses it without).
- `briefs/holistic-sealed-v2.md`: approved by the key holder, 5 Dec 2026, as written (COMMON-v2, the `--key-fp` seal
  line). Cycle 2 uses it.

## A full cycle
Run at the end of a phase, or when a delta changes a claim in (a). It costs about 5 agent runs and several hours.

| Step | Who | What | Command or brief |
|---|---|---|---|
| 0 | Claude | STK audit: are the readers each domain needs checked? Fix and test any that aren't | `stk_audit.py` (part of the snapshot) |
| 1 | Claude | A snapshot of the whole corpus through the STK | `python3 -I tools/GrowingBlackBeans/evaluation/snapshot.py` |
| 2 | Fable A | The holistic read, sealed when done. Claude only launches it, with the frozen brief and the cycle name, and reads nothing it writes | `briefs/holistic-sealed-v2.md` (v1 for cycle 1) |
| 3 | Claude, Fable B | Speed, smooth and stable, each analyst separately | `briefs/domain-*-v1.md` |
| 4 | Claude | Join the six domain reads into one holistic assessment | `briefs/join-v1.md` |
| 5 | the key holder, then Claude | The key holder unseals; Claude cuts both reports into claims, the key holder checks the cut, Claude scores it | `seal.py unseal <cycle>`, `RUBRIC.md` |
| 6 | Claude | Rewrite `CURRENT.md`; add the `CYCLES.md` entry | |

**Independence rules:**
- Fable A and Fable B are separate agents; nothing passes between them.
- Claude doesn't message either one after launch.
- Fable A's reply to Claude carries only its seal line.
- Fable B doesn't see Claude's domain reads, and Claude doesn't see Fable B's, until step 4.

## A delta (each new batch or measurement)
1. Make a snapshot (step 1). The batch's runs are in it like every other run.
2. Read the new runs against `CURRENT.md`, group by group, with the same tools and seam map.
3. Add a `DELTAS.md` entry: what was measured, which claims in (a) it touches, and the verdict: confirms, sharpens,
   contradicts, or outside (a). A contradiction, or a change to a measured claim, triggers a full cycle.

## The seal key
Each person who runs a cycle makes their own key; the key is never shared. Once, in a terminal:
`python3 -I tools/GrowingBlackBeans/evaluation/seal.py make-key`. It asks for a passphrase, which only you know. The
private key goes to `GHB_SEAL_DIR` (default `~/.ghb-seal/`, never into the evaluation folder or GHB); the public half
to `sealed/seal-public.pem`. Without the passphrase no one, Claude included, can open a sealed read. Record the
fingerprint `make-key` prints in `CYCLES.md`: the sealer passes it to `seal --key-fp`, and `unseal`/`verify` check the
opened read against it and the hash the sealer reported (`--expect`), both kept outside `EVAL_DIR`.
