# capture/ — picture A/B tools (stills, pairing, junk-frame + streak checks)

Small tools for judging *what the picture looks like* across two builds, where a frame-rate number can't: full-size
stills at fixed scene marks, a side-by-side A/B page with a difference image and SSIM/PSNR, a detector for the
full-screen garbage frame that can show up at an area load, and a far-detail streak check. I use these to compare a
build's output frame by frame instead of going by eye alone.

Needs Python 3 (standard library only — no Pillow/numpy) and `ffmpeg`/`ffprobe`. Nothing here writes to a console;
the only network use is `grab_stills.py`'s `shot`/`route` modes reading screenshots from OBS on its WebSocket.

## The pieces
| file | what it is |
|---|---|
| `marks.py` | parses a marks file (`<name> <seconds> [# note]`); shared by the tools |
| `obs_client.py` | tiny stdlib OBS WebSocket client (screenshot only), used by grab_stills |
| `grab_stills.py` | full-size 1080p PNG stills at route marks — from OBS live, or from a recording |
| `pair_ab.py` | one local HTML per pair: control vs arm full size + a diff image + SSIM/PSNR, most-different first; `--region` focuses on a band |
| `junk_detect.py` | finds a full-screen garbage frame via ffmpeg scene-change score (calibrated) |
| `movie-readbacks-spec.md` | how to measure a movie/cutscene decode from the logs (for the movie-decoder switches) |
| `marks-*.example.txt` | example marks files to copy and edit per route |
| `desk/desk-test.py` | offline self-test (fake OBS + synthetic video/images); no console, no network out |

## grab_stills.py
Stills are saved at native size (1920×1080) as lossless PNG, named **`<run>-<arm>-<mark>.png`**.
```bash
# pull every mark from a run's recording afterwards (no OBS, exact seek) — the simplest path.
# --offset = the video time of the run's anchor (marks are seconds from the anchor; the recording starts at boot).
python3 grab_stills.py from-video run2601.mov --route marks.txt --run run2601 --arm A --offset 3.5 --outdir stills/run2601-A
# or grab live from OBS, timed to the run's clock zero (unix time it started):
python3 grab_stills.py route --obs 127.0.0.1:4455 --route marks.txt --run run2601 --arm A --anchor <unixtime>
# or one grab on demand (fired when the run reaches a mark):
python3 grab_stills.py shot --obs 127.0.0.1:4455 --run run2601 --arm A --mark foliage --outdir stills/run2601-A
```
For the live modes, set OBS's Video Capture Device format to **1920×1080 60 fps** by hand first (its format menu) —
some cards fall back to 20 fps on a preset — and keep the capture filling the 1080p canvas so the grab is full-size.
Get `--offset` wrong and you pull unmatched frames (SSIM craters — that's the symptom).

## pair_ab.py
```bash
python3 pair_ab.py --control stills/run2601-A --arm stills/run2602-B --out ab/2601-vs-2602 \
                   --marks marks.txt --pair-name "A vs B"
# -> ab/2601-vs-2602/index.html (open locally), plus diff-<mark>.png
```
Marks are matched by the `-<mark>.png` suffix, so the two runs can have any run/arm prefix. Clicking a thumbnail opens
the still at **1:1** — do that for a resolution change, whose softness won't show in a thumbnail. SSIM 1.000 =
identical; the "same/DIFFERS" tag (`--same-ssim`, default 0.995) is a **hint** — the verdict is the 1:1 stills by eye
plus whatever numbers the run already produces. **Calibrate `--same-ssim` per route** from a real same-view pair first:
an fps overlay and a lossy recording pull a true same-view pair below 1.0, so 0.995 is only a starting point.
`--region x,y,w,h` restricts SSIM and the diff to one band (e.g. a strip where a specific artefact shows).

## junk_detect.py — the full-screen garbage frame at an area load
A few frames of full-screen garbage can appear a second or two after an area loads (pale bands and coloured blocks, or
near-black with scattered patches), lasting ~0.1–0.9 s. Global colour/brightness/sharpness stats do **not** separate it
from a normal frame — it averages out — so detection is **temporal**: ffmpeg's scene-change score (`scdet`) spikes
going into the garbage and again coming out, both above the load's own black↔picture transition.
```bash
python3 junk_detect.py run2601.mov --window 180:50     # scan the load window (file seconds)
# -> confirmed garbage events (an in+out spike pair) and any lone spikes to check; exit 2 if a garbage event is found.
```
**Calibration:** on my own clips the garbage spiked at ~16–20 (clear) and ~10–14 (a subtle one on black), while a clean
load peaked at ~7.9. Default `--threshold 9.0` sits between and got all three right. A raw recording (no overlay, no
name-card) gives a wider margin; re-confirm the threshold on your own clean loads, and run it over every load, counting
the rate. The threshold is per capture source: it was calibrated on those three clips only, and the scene score depends on
the capture's frame rate (the PS5 recordings are 59.94 fps; an OBS capture at 20 fps, as before 18 Nov, scores differently).

**Not the flash counter.** `junk_detect.py` looks for garbage frames at a load (a scene-score spike in and out).
`../flash-counter/` (`count_flashes.py`, `bright_scan.py`, thresholds in `rule.py`) counts short dark/bright flashes in
lit gameplay: grid cells that dip or rise against their own before/after medians and come back. They measure different
things; a load-garbage event is not what the flash rule targets (in whole-video mode `count_flashes.py` even leaves
black/loading stretches out), so don't read one tool's count as the other's.

They can overlap, though (GrowingBlackBeans, from reading the code, not yet from a run): the pale banded garbage is
brighter than the field, so `count_flashes.py` (dips only) mostly misses it; that is `bright_scan.py`'s side. The
near-black garbage does dip: a burst under ~0.15 s with lit field on both sides likely counts, a longer one (up to
~0.88 s) likely counts once but shorter than it is, and one within ~0.35 s of the load's black is not judged at all.
So both tools can see a dark garbage burst, the counter may undercount or miss it near the black, and the two counts
must not be added. One `count_flashes.py --from/--to` over a clip with a known garbage burst would settle it.

## far-detail streak check
Some builds render far detail (distant trees, a far wall) as blocky coloured streaks. Pull stills at marks where the far
detail is in view, then diff the band it sits in:
```bash
python3 grab_stills.py from-video A.mov --route marks-fartree.txt --run A --arm buildA --offset <anchor>
python3 grab_stills.py from-video B.mov --route marks-fartree.txt --run B --arm buildB --offset <anchor>
python3 pair_ab.py --control stills/A-buildA --arm stills/B-buildB --marks marks-fartree.txt \
                   --region 480,240,960,140 --out ab/fartree --pair-name "far detail: A vs B"
```
**Alignment caveat:** two separately-steered walks won't be pixel-aligned, so a band diff can show the camera offset,
not just the streak. For a clean A/B, pick a mark where both arms hold the same framing (a brief stop), or judge per
still (the streak is a strong, specific colour, so "fraction of the band that is that colour" is a robust per-still
measure). The diff view is for the eye.

Run the self-test any time: `python3 desk/desk-test.py` (needs ffmpeg; no console).
