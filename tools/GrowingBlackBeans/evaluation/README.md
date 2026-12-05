# tools/GrowingBlackBeans/evaluation: the evaluation pipeline

Reads every run we have (GHB's `runs/` and, if you set it, your own local run folders) through the STK, and
writes one snapshot that analysts read. The method, the briefs and our current results are in
[`docs/GrowingBlackBeans/evaluation/`](../../../docs/GrowingBlackBeans/evaluation/README.md).

## What each script does
- `snapshot.py`: step 1, the whole snapshot. Runs the scripts below in order and writes a `manifest.json`
  (GHB commit, tool hashes, run counts).
- `enumerate.py`: finds every run folder; drops copies with the same id and the same last log stamp.
- `corpus_read.py`: eglog over every run: one row a run, one row a 5 s window.
- `join.py`: joins the scorer's columns (`stk_index.py`) onto that, by path.
- `content_dups.py`: drops copies with the same 5 s lines (a GHB copy is kept before a local one).
- `analyze.py`: places (the scorer's route windows, via `stk_spans.py`), eras, instruments; group medians.
- `run_frame_split.py`: Vampinity's `frame_split.py` on the field route's windows, as a cross-check.
- `stk_audit.py`: step 0, coverage of each smooth and stable number, and cross-checks on a sample.
- `stk_spans.py`: the stamps of each scored route window, taken from `stk_score.py` itself (no copy of its logic).
- `seal.py`: seals the holistic read so no one reads it before the comparison.
- `snapshot_lib.py`: the era rule and the cache class.
- `evalconfig.py`: the settings below. `python3 -I evalconfig.py` prints what it found.

## Settings (environment variables)
| Variable | What | Default |
|---|---|---|
| `GHB` | a GreenHatBoy clone; its `runs/` are read | the checkout this folder is in |
| `EVAL_STK_ROOT` | a toolkit laid out as `<root>/eglog` and `<root>/stk` | unset |
| `EVAL_EGLOG_DIR` | folder with `eglog.py` (and `memfree.py`, if you have it) | `$GHB/tools/GrowingBlackBeans/eglog` |
| `EVAL_STK_DIR` | folder with `stk_score.py`, `stk_index.py` | `$GHB/tools/stk` |
| `EVAL_PKG` | your own local run folders, read besides GHB's | unset: GHB's runs only |
| `EVAL_DIR` | where `snapshots/`, `cycles/`, `sealed/` go; refused inside the clone | `$EVAL_PKG/EVALUATION`, else `~/ghb-evaluation` |
| `GHB_SEAL_DIR` | your private seal key | `~/.ghb-seal` |
| `STK_ALPHA_ENV` | the control build's `env.txt`, for the scorer | none: required by `snapshot.py` |

From a fresh clone, nothing else is needed:

    STK_ALPHA_ENV=envs/Vampinity/play-v40.env.txt EVAL_DIR=../my-evaluation python3 -I tools/GrowingBlackBeans/evaluation/snapshot.py

Paths may be relative; they are resolved where you set them. `EVAL_DIR` must be outside the clone (the tools refuse
otherwise, and `.gitignore` covers `evaluation/`): snapshots carry local paths and are large, so they stay local.

## The seal key is your own
The sealed read is encrypted to a key only its holder can open. **Each person makes their own key; the key is
never shared, sent or committed.** Once, in a terminal:

    python3 -I tools/GrowingBlackBeans/evaluation/seal.py make-key

It asks for a passphrase. The private half goes to `GHB_SEAL_DIR` (default `~/.ghb-seal/`), the public half
to `$EVAL_DIR/sealed/seal-public.pem`. Without your passphrase, no one (no assistant either) can open what was
sealed to your key. It prints the public key's fingerprint: record it in `CYCLES.md`.

What shows the sealed read wasn't changed is kept outside `EVAL_DIR`: the fingerprint (in `CYCLES.md`, given to the
sealer, who passes `seal --key-fp`) and the plaintext hash the sealer reports in its final reply. Open and check with
both:

    python3 -I tools/GrowingBlackBeans/evaluation/seal.py unseal <cycle> --expect <reported hash> --key-fp <fingerprint>

`seal` only takes `$EVAL_DIR/sealed/<cycle>/staging` (it deletes what it seals), and cycle names can't leave `sealed/`.

## Notes
- `memfree.py` isn't in GHB yet. Without it, `stk_audit.py` skips the largest-free-block cross-check and
  says so.
- The pipeline needs the STK as on `main` since #66 (eglog's GPU-time placement and hitch rule, `probes.py`,
  `runner_record.py`). The hitch share is eglog's own flag, so a toolkit without #66 gives the older rule's numbers.
- Standard library only; needs `openssl` for `seal.py`.

## Tests

    python3 -I -m unittest discover -s tools/GrowingBlackBeans/evaluation/tests -v
