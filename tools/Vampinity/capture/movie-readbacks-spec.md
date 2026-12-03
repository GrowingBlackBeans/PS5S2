# Movie-window readbacks — how to measure the movie (AV1) decoder switches

The movie-decoder switches (`AV1_THREADS`, `AV1_FRAME_DELAY`) **act only while a movie/cutscene plays**, so a field
walk never exercises them. Test them on a route that actually plays a movie — the opening cutscene of a new game is the
simplest — and read the decode from the logs. This spec says what to read, and when, so the decoder isn't perturbed.

## The window
- The AV1 decoder **configures** when the first movie starts: a log line like
  `nx2:vdecsvc configure codec "video/av1" 1920x1080 rate 60`. Key off that line, not a fixed second — the time varies
  by route (a new-game run configures it earlier than a load-from-save run).
- From then it counts decoded frames on a syncpoint. Measure across the movie spans — chiefly the opening cutscene.
- A route's opening usually takes **no picture readbacks during the movie** on purpose (inputs start after it).
  **Keep it that way:** don't fire a live screenshot during a movie — a readback can stall or reorder the decoder and
  corrupt the number you want. Measure from **passive log metrics**; take stills only **after the fact from the
  recording** (`grab_stills from-video`).

## What to read, per arm, across the movie spans
All of these are already in the emulator log; the kit just windows and summarises them.

1. **Decode throughput (primary).** `nx2:vdecsvc counts decoded frames on syncpoint N from M` — the counter `M` climbs
   as the movie decodes. **Decode rate = ΔM / Δt across the window; a decoder stall shows as the counter not
   advancing.** This is the cleanest signal.
2. **Decoder back-pressure.** Count `nx2:vdecsvc input queue full (… packets, … submitted): refusing busy` inside the
   window — the decoder falling behind. Rising with an arm = that arm starves the decoder.
3. **Movie frame pacing.** From the 5-second present lines, the median and worst frame time **in the movie window only**.
4. **Dropped / repeated movie frames.** A gap or repeat in the present cadence during the window.

**Do NOT** grep for `MOVIE_PACE` / `MOVIE_CLOCK` log lines — those switches change behaviour but emit no named lines
(verified: none printed even with both on). Judge pace from signals 1 and 3.

## Metrics the kit should emit (one row per start)
```
arm  movie_window  decoded_frames  decode_fps  vdec_refuse_busy  movie_fps_med  movie_frame_worst_ms  dropped
```
Aggregate per arm (control / AV1_THREADS-removed / AV1_FRAME_DELAY-removed), enough controls for a real verdict.

## Reads
- `AV1_THREADS` removed → more "refusing busy" and worse movie frame times → threads help; quiet → "removed, no harm
  seen (movie)".
- `AV1_FRAME_DELAY` removed → watch latency vs smoothness: fewer buffered frames can lower latency but raise dropped/late
  frames. Judge on back-pressure + dropped frames, not field fps.
- Field-route numbers must **not** move for either line (they act only in movies); if they do, something else changed.

## Optional stills
Use a movie marks file with `grab_stills from-video <recording>` to pull full-size stills at a couple of movie moments,
then `pair_ab.py` for a by-eye A/B of movie sharpness/tearing. Stills are secondary — the verdict is the timing numbers.
