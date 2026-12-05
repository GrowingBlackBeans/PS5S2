#!/usr/bin/env python3
"""eglog: one parser for EglantinePS5 run logs, for people and agents.

A run is a folder holding eden_log.txt or eden_log.txt.gz, and optionally stderr.log(.gz) (or logs/stderr.log),
env.txt, run.json and logs/boot-trace.txt. Works on both the packed shared-repo layout and a raw copied folder.

Library:
    import eglog
    run = eglog.load("runs/GrowingBlackBeans/2026-11-11-R120a")
    run.windows        # list of Window: one per nx2:vi2 5 s line, enriched (regime, split stats, GPU time, pipelines)
    run.summary()      # dict: play fps, regimes, stage budget per regime, hitches with causes
    run.env            # dict of env switches

CLI:
    eglog.py summary RUN [RUN ...]          one line per run
    eglog.py windows RUN [--csv]            every 5 s window with everything joined
    eglog.py json RUN                       the full summary as JSON
    eglog.py families RUN                   which log line families the run has (what you can ask it)

Definitions (keep them in one place; see LOGS.md for every line family):
    play window   fps < 45 and at least 40 frames, and not a load window (worst < 500 ms)
    regime        by the present's fence wait per frame AND the back's idle time:
                    light   fence < 1 ms and the back idle >= 20% (the game's CPU sets the pace)
                    queued  fence < 1 ms but the back busy > 80%: the GPU side throttles the game through the
                            command queue without a present wait (seen at heavy stands)
                    mid     fence 1-5 ms
                    heavy   fence >= 5 ms (the GPU side sets the pace)
                  (windows without split data: light/mid/heavy by fence only)
    phase         door = first play-ish window after 35 s with a frame >= 300 ms; standing = door+10..door+60 s,
                  walking = door+70 s on. Hand-played routes only: scripted routes keep phase "".
    era           "full-wait" (EDEN_NX2_FRAMES_AHEAD not 1, or standing fence > 15 ms) or "ahead-1"; never pool them.
    back busy     1000 - "back idle" from the split's per-second line, per frame (no profiler needed)
    split         "GPU split per second" lines come every 10 s with per-second averages; a window takes the line whose
                  10 s interval holds the window's midpoint.
    GPU time      EDEN_GPU_TIME lines have no timestamps; placed in time (4 Dec: heap.log fit, else end-anchored; LOGS.md)
Standard library only.
"""
from __future__ import annotations

import csv
import gzip
import json
import os
import bisect
import re
import statistics as st
import sys
from dataclasses import dataclass, field, asdict

TS = re.compile(r"^\[\s*([\d.]+)\]")
FPS5 = re.compile(r"nx2:vi2 5 s: (\d+) frames, ([\d.]+) fps, mean ([\d.]+) ms, 1% low ([\d.]+) ms, "
                  r"worst ([\d.]+) ms, fence ([\d.]+) ms")
SPLIT = re.compile(r"GPU split per second: back idle ([\d.]+) ms, (\d+) ring words, front waited ([\d.]+) ms(.*)")
SITE = re.compile(r"([a-z][a-z \-]+?) ([\d.]+) ms \((\d+)/s, longest ([\d.]+) ms\)")
PIPE = re.compile(r"(Graphics|Compute) pipeline built on the GPU thread in ([\d.]+) ms: ([^\n]*)")
GPUTIME = re.compile(r"EDEN_GPU_TIME wall_ms=([\d.]+) busy_ms=([\d.]+) submissions=(\d+) max_ms=([\d.]+)")
HEAP_FRAME = re.compile(r"EDEN_VULKAN_FRAME frames=(\d+) seconds=([\d.]+) ")
HEAP_GPU = re.compile(r"EDEN_GPU_TIME wall_ms=([\d.]+) busy_ms=([\d.]+) submissions=(\d+) max_ms=([\d.]+)(?: |$)")
SVCPROF = re.compile(r"EDEN_GBB_SVCPROF t(\d+) (\d+) ms, (\d+) frames \(([\d.]+) ms/frame\): in svc (\d+) ms "
                     r"\(([\d.]+)/frame\), outside (\d+) ms \(([\d.]+)/frame\)")
GUARD = re.compile(r"EDEN_UP_AHEAD_GUARD copies: (\d+) pages copied before a write .*?most (\d+) of (\d+)\), "
                   r"the pool was full (\d+) times")
BUILD = re.compile(r"diagnostic build ([\d.]+) \(([^)]*)\), firmware sdk_version (0x[0-9a-f]+)")
TC_CREATED = re.compile(r"Texture cache last 600 frames: created (\d+) images, deleted (\d+)")
TC_UPLOADS = re.compile(r"Texture cache last 600 frames: (\d+) uploads from guest memory, (\d+) MiB")
MARGINS = re.compile(r"Memory margins: base (\d+) MiB, out of memory (\d+) MiB, block slack (\d+) MiB")
LIVE_END = re.compile(r"Live switches: phase (\d+) '([^']*)' ended after ([\d.]+) s: (\d+) frames in ([\d.]+) s = ([\d.]+) fps, "
                      r"mean ([\d.]+) ms, 1% low ([\d.]+) ms, worst ([\d.]+) ms")
VITALS = re.compile(r"EDEN_GBB_VITALS (.*)")
ENVLINE = re.compile(r"EDEN_GBB_ENV count=(\d+)(.*)")
MARK = re.compile(r"EDEN_GBB_MARK n=(\d+)")
FLIGHT = re.compile(r"EDEN_GBB_FLIGHT: frame of ([\d.]+) ms at ([\d.]+) s; last 2 s \((\d+) events\) (written to|FAILED to write) (\S+)")
LAUNCH = re.compile(r"\[EglantinePS5\] launch: (.*)")
TIMELINE_DONE = re.compile(r"EDEN_GBB_TIMELINE: (\d+) events .* (written to|FAILED to write) (\S+)")
BACKCALLS = re.compile(r"EDEN_GBB_BACK 5 s \(ms per s\): busy ([\d.]+), waiting ([\d.]+), idle hook ([\d.]+)")

LIGHT_MAX, HEAVY_MIN = 1.0, 5.0


def _open(path):
    if path.endswith(".gz"):
        return gzip.open(path, "rt", errors="replace")
    return open(path, errors="replace")


def _first(folder, *names):
    for n in names:
        p = os.path.join(folder, n)
        if os.path.exists(p):
            return p
    return None


@dataclass
class Window:
    t: float                  # log seconds at the end of the window
    frames: int
    fps: float
    mean_ms: float
    low1_ms: float            # 1% low frame time
    worst_ms: float
    fence_ms: float           # present fence wait per frame
    kind: str = ""            # load / menu / play
    regime: str = ""          # light / mid / heavy (play windows only)
    ring_kwords_per_frame: float | None = None
    back_busy_ms_per_frame: float | None = None
    front_waited_ms_per_frame: float | None = None
    drains: dict = field(default_factory=dict)      # site -> [ms per frame, count per frame]
    gpu_busy_pct: float | None = None
    gpu_ms_per_frame: float | None = None
    gpu_submissions_per_frame: float | None = None
    pipelines: int = 0
    pipeline_ms: float = 0.0
    back_idle_ms_s: float | None = None
    phase: str = ""           # standing / walking / "" (see module docstring)


class Run:
    def __init__(self, folder):
        self.folder = folder.rstrip("/")
        self.name = os.path.basename(self.folder)
        log = _first(self.folder, "eden_log.txt", "eden_log.txt.gz")
        if not log:
            raise FileNotFoundError(f"no eden_log in {folder}")
        self.log_path = log
        self.stderr_path = _first(self.folder, "stderr.log.gz", "stderr.log", "logs/stderr.log")
        self.meta = json.load(open(os.path.join(self.folder, "run.json"))) if os.path.exists(
            os.path.join(self.folder, "run.json")) else {}
        self.env = {}
        envp = _first(self.folder, "env.txt")
        if envp:
            for line in open(envp, errors="replace"):
                line = line.strip()
                if line and not line.startswith("#") and "=" in line:
                    k, v = line.split("=", 1)
                    self.env[k.strip()] = v.strip()
        self.build = self.build_time = self.firmware = None
        bt = _first(self.folder, "logs/boot-trace.txt", "boot-trace.txt")
        if bt:
            m = BUILD.search(open(bt, errors="replace").read())
            if m:
                self.build, self.build_time, self.firmware = m[1], m[2], m[3]
        if not self.build and self.meta.get("build"):
            self.build = (self.meta["build"] or {}).get("version")
        self._parse()

    # ---- parsing -------------------------------------------------------------------------------------------
    def _parse(self):
        self.windows: list[Window] = []
        self.split: list[dict] = []
        self.pipelines: list[tuple] = []          # (t, ms, kind, detail)
        self.svcprof: list[tuple] = []            # (t, tid, frames, ms/frame, svc/frame, outside/frame)
        self.guard: list[tuple] = []              # (t, copies, most, pool, full)
        self.backcalls: list[tuple] = []          # (t, busy, waiting, hook)
        self.vitals: list[dict] = []              # EDEN_GBB_VITALS, one per second (patch 0922)
        self.effective_env = None                 # EDEN_GBB_ENV (patch 0923): what the process really had
        self.marks: list[tuple] = []              # (t, n) touchpad + R3 markers (patch 0923)
        self.flights: list[dict] = []             # EDEN_GBB_FLIGHT dumps (patch 0923)
        self.timeline_file = None                 # EDEN_GBB_TIMELINE result line (patch 0923)
        self.tc_created: list[tuple] = []         # (t, images created, deleted) per 600 frames
        self.tc_uploads: list[tuple] = []         # (t, uploads, MiB) per 600 frames
        self.margins: list[tuple] = []            # (t, out of memory MiB, block slack MiB)
        self.live_phases: list[dict] = []         # in-run live-switch phases (EDEN_UP_LIVE_SWITCHES)
        self.families: dict[str, int] = {}
        fam = re.compile(r"^\[\s*[\d.]+\] [\w.]+ <\w+> ([\w/.\-]+):\d+:(\w+)")
        with _open(self.log_path) as fh:
            for line in fh:
                m = TS.match(line)
                if not m:
                    continue
                t = float(m[1])
                f = fam.match(line)
                if f:
                    k = os.path.basename(f[1]) + ":" + f[2]
                    self.families[k] = self.families.get(k, 0) + 1
                w = FPS5.search(line)
                if w:
                    self.windows.append(Window(t, int(w[1]), float(w[2]), float(w[3]), float(w[4]), float(w[5]),
                                               float(w[6])))
                    continue
                s = SPLIT.search(line)
                if s:
                    rec = {"t": t, "back_idle": float(s[1]), "ring": int(s[2]), "front_waited": float(s[3]),
                           "sites": {}}
                    for sm in SITE.finditer(s[4]):
                        rec["sites"][sm[1].strip()] = (float(sm[2]), int(sm[3]), float(sm[4]))
                    self.split.append(rec)
                    continue
                p = PIPE.search(line)
                if p:
                    self.pipelines.append((t, float(p[2]), p[1], p[3][:80]))
                    continue
                sp = SVCPROF.search(line)
                if sp:
                    self.svcprof.append((t, int(sp[1]), int(sp[3]), float(sp[4]), float(sp[6]), float(sp[8])))
                    continue
                g = GUARD.search(line)
                if g:
                    self.guard.append((t, int(g[1]), int(g[2]), int(g[3]), int(g[4])))
                    continue
                m2 = VITALS.search(line)
                if m2:
                    rec = {"t": t}
                    for kv in m2[1].split():
                        if "=" in kv:
                            k, v = kv.split("=", 1)
                            try:
                                rec[k] = float(v)
                            except ValueError:
                                rec[k] = v
                    self.vitals.append(rec)
                    continue
                m2 = ENVLINE.search(line)
                if m2:
                    self.effective_env = dict(kv.split("=", 1) for kv in m2[2].split() if "=" in kv)
                    continue
                m2 = MARK.search(line)
                if m2:
                    self.marks.append((t, int(m2[1])))
                    continue
                m2 = FLIGHT.search(line)
                if m2:
                    self.flights.append({"t": t, "frame_ms": float(m2[1]), "events": int(m2[3]),
                                         "ok": m2[4] == "written to", "path": m2[5]})
                    continue
                m2 = TIMELINE_DONE.search(line)
                if m2:
                    self.timeline_file = {"events": int(m2[1]), "ok": m2[2] == "written to", "path": m2[3]}
                    continue
                m2 = TC_CREATED.search(line)
                if m2:
                    self.tc_created.append((t, int(m2[1]), int(m2[2])))
                    continue
                m2 = TC_UPLOADS.search(line)
                if m2:
                    self.tc_uploads.append((t, int(m2[1]), int(m2[2])))
                    continue
                m2 = MARGINS.search(line)
                if m2:
                    self.margins.append((t, int(m2[2]), int(m2[3])))
                    continue
                m2 = LIVE_END.search(line)
                if m2:
                    tail = line.split(" | ", 1)[1].strip() if " | " in line else ""
                    self.live_phases.append({"t": t, "phase": int(m2[1]), "label": m2[2], "frames": int(m2[4]),
                                             "fps": float(m2[6]), "mean_ms": float(m2[7]), "low1_ms": float(m2[8]),
                                             "worst_ms": float(m2[9]), "switches": tail})
                    continue
                b = BACKCALLS.search(line)
                if b:
                    self.backcalls.append((t, float(b[1]), float(b[2]), float(b[3])))
        self.gpu = []
        self.menu = {}
        # Some builds write EDEN_GPU_TIME to heap.log rather than stderr: look in both.
        self.heap_path = _first(self.folder, "heap.log.gz", "heap.log", "logs/heap.log")
        self.gpu_source = None
        if self.stderr_path:
            with _open(self.stderr_path) as fh:
                err = fh.read()
            self.gpu = [(float(m[1]), float(m[2]), int(m[3]), float(m[4])) for m in GPUTIME.finditer(err)]
            if self.gpu:
                self.gpu_source = "stderr"
        if not self.gpu and self.heap_path:
            with _open(self.heap_path) as fh:
                heap = fh.read()
            # One pass, one full pattern per line kind (review of #65): heap.log is one stdout, so line order is time
            # order. A truncated or prefixed line matches neither and is skipped, so the GPU lines and their place
            # among the frame blocks can't drift apart.
            seq, gpu = [], []
            for line in heap.split("\n"):
                m = HEAP_FRAME.match(line)
                if m:
                    seq.append(("F", int(m[1]), float(m[2]))); continue
                m = HEAP_GPU.match(line)
                if m:
                    gpu.append((float(m[1]), float(m[2]), int(m[3]), float(m[4]))); seq.append(("G", len(gpu) - 1))
            self.gpu = gpu
            if self.gpu:
                self.gpu_source = "heap.log"
                self.heap_seq = seq
        if not self.stderr_path:
            err = ""
        if err:
            # The launcher's menu settings ("[EglantinePS5] launch: Performance: ..., unsafe CPU on, ...").
            # "unsafe CPU" is the menu's Faster CPU emulation.
            for m in LAUNCH.finditer(err):
                text = m[1].strip()
                if text.startswith("Profile"):
                    continue  # can be an account name; never surfaced
                if text.startswith("Performance:"):
                    for part in text[len("Performance:"):].split(","):
                        part = part.strip()
                        if part.endswith(" on") or part.endswith(" off"):
                            k, v = part.rsplit(" ", 1)
                            self.menu[k] = v
                elif ":" in text:
                    k, v = text.split(":", 1)
                    self.menu[k.strip()] = v.strip()
                else:
                    self.menu.setdefault("renderer", text)
        self._enrich()

    def _enrich(self):
        for w in self.windows:
            mid = w.t - 2.5
            inside = [sp for sp in self.split if sp["t"] - 10 < mid <= sp["t"]]
            if inside and w.fps > 0:
                sp = inside[0]
                fr = w.fps
                w.back_idle_ms_s = sp["back_idle"]
                w.ring_kwords_per_frame = round(sp["ring"] / fr / 1000, 1)
                w.back_busy_ms_per_frame = round((1000 - sp["back_idle"]) / fr, 2)
                w.front_waited_ms_per_frame = round(sp["front_waited"] / fr, 2)
                w.drains = {k: [round(ms / fr, 2), round(n / fr, 1)] for k, (ms, n, _) in sp["sites"].items()}
            if w.fps >= 45:
                w.kind = "menu"
            elif w.frames < 40 or w.worst_ms >= 500:
                w.kind = "load"
            else:
                w.kind = "play"
                if w.fence_ms >= HEAVY_MIN:
                    w.regime = "heavy"
                elif w.fence_ms >= LIGHT_MAX:
                    w.regime = "mid"
                elif w.back_idle_ms_s is not None and w.back_idle_ms_s < 200:
                    w.regime = "queued"
                else:
                    w.regime = "light"
            ps = [p for p in self.pipelines if w.t - 5 < p[0] <= w.t]
            w.pipelines, w.pipeline_ms = len(ps), round(sum(p[1] for p in ps), 1)
        # phases (hand-played routes): door, then standing and walking
        self.door_t = None
        script = ((self.meta.get("route") or {}).get("script") or "")
        if not script.endswith(".txt"):
            for w in self.windows:
                if w.t > 35 and w.worst_ms >= 300 and w.fps < 45:
                    self.door_t = w.t
                    break
            if self.door_t is not None:
                for w in self.windows:
                    if w.kind == "play":
                        if self.door_t + 10 <= w.t <= self.door_t + 60:
                            w.phase = "standing"
                        elif w.t >= self.door_t + 70:
                            w.phase = "walking"
        # era
        stand = [w.fence_ms for w in self.windows if w.phase == "standing"]
        fa = self.env.get("EDEN_NX2_FRAMES_AHEAD")
        self.era = "full-wait" if (fa is not None and fa != "1") or (stand and st.median(stand) > 15) else (
            "ahead-1" if fa == "1" else "unknown")
        # GPU time (4 Dec 2026): placed in time, not counted from the end. The GPU lines run on their own ~5 s clock
        # and keep coming through loads with no presents, so counting them back from the session's end shifted every
        # line before a long load (cold starts read 1-12 ms a frame on the field walk instead of ~30). Now:
        # - heap.log (the alpha): each GPU line's time is its running wall clock; its place among the frame blocks
        #   (heap.log's line order) fixes that clock against the blocks' own running clock; the blocks are fitted
        #   to eden's 5 s lines by fps (the shift with the smallest mean fps difference).
        # - stderr only: the GPU clock is anchored at the last window, then shifted up to +-7.5 s to the most
        #   negative busy/fps correlation (the old rule's idea, on time instead of counts).
        # Each window gets the GPU busy time that overlaps it.
        self.gpu_offset = None
        self.gpu_align = None
        if self.gpu and self.windows:
            spans = self._gpu_spans()
            if spans:
                for w in self.windows:
                    a, b = w.t - 5.0, w.t
                    busy = subs = cover = 0.0
                    for s0, s1, g in spans:
                        o = min(b, s1) - max(a, s0)
                        if o > 0:
                            f = o / (s1 - s0); busy += g[1] * f; subs += g[2] * f; cover += o
                    if cover >= 4.0 and w.frames:
                        w.gpu_busy_pct = round(busy / (cover * 1000.0) * 100, 1)
                        w.gpu_ms_per_frame = round(busy * 5.0 / cover / w.frames, 2)
                        w.gpu_submissions_per_frame = round(subs * 5.0 / cover / w.frames, 1)

    def _gpu_spans(self):
        """[(start s, end s, gpu line)] on the eden clock, or [] if the lines can't be placed (review of #65 applied)."""
        cum, ends = 0.0, []
        for g in self.gpu:
            cum += g[0] / 1000.0; ends.append(cum)
        warn = []
        seq = getattr(self, "heap_seq", None)
        if self.gpu_source == "heap.log" and seq and sum(1 for s in seq if s[0] == "F") >= 6:
            # The blocks' clock, and the GPU clock's offset c against it from the line order: a GPU line written between
            # two blocks ended after the first block's end and before the next block's end.
            fcum, blocks, prev_end, waiting = 0.0, [], None, []
            lo, hi = -1e18, 1e18
            for s in seq:
                if s[0] == "F":
                    start = fcum; fcum += s[2]
                    blocks.append((start, fcum, s[1] / s[2] if s[2] else 0.0))
                    for k in waiting: hi = min(hi, fcum - ends[k])
                    waiting, prev_end = [], fcum
                else:
                    if prev_end is not None: lo = max(lo, prev_end - ends[s[1]])
                    waiting.append(s[1])
            if lo > -1e17 and hi < 1e17:
                if lo > hi: warn.append("line order inconsistent")
                c = (lo + hi) / 2 if lo <= hi else lo
            else:
                c = lo if lo > -1e17 else (hi if hi < 1e17 else 0.0)
            # The blocks against eden's 5 s lines. Each block's fps is compared with the overlap-weighted fps of the
            # windows it covers at shift d, so the cost has one sharp minimum instead of a flat 5 s band; of any tie,
            # the middle is taken (the earliest tie put each window one window early).
            wt = [w.t for w in self.windows]; wf_ = [w.fps for w in self.windows]
            def cost(d):
                diffs, used = [], 0
                for a, b, fps in blocks:
                    a += d; b += d; num = den = 0.0
                    i = bisect.bisect_right(wt, a)
                    while i < len(wt) and wt[i] - 5.0 < b:
                        o = min(b, wt[i]) - max(a, wt[i] - 5.0)
                        if o > 0: num += wf_[i] * o; den += o
                        i += 1
                    if den >= 0.8 * (b - a):
                        diffs.append(abs(num / den - fps)); used += 1
                return (st.mean(diffs) if len(diffs) >= 6 else 1e9), used
            lo_d = self.windows[0].t - blocks[-1][1] - 30; hi_d = self.windows[-1].t - blocks[0][1] + 30
            grid = [lo_d + 0.5 * i for i in range(int((hi_d - lo_d) / 0.5) + 1)]
            scored = [(cost(d), d) for d in grid]
            best_cost = min(x[0][0] for x in scored) if scored else 1e9
            if best_cost > 5.0:
                # review of #65: say the fit was rejected, so the report doesn't read "no GPU time lines"
                self.gpu_align = ("heap fit rejected (no shift matched 6 blocks)" if best_cost >= 1e9 else
                                  f"heap fit rejected (mean fps diff {best_cost:.2f} > 5); GPU time not placed")
                return []
            # of the shifts as good as the best, keep those that match the most blocks (a wrong shift parks blocks in
            # gaps with no windows, where they can't disagree), then take the middle of what's left
            near = [(cv, d) for (cv, d) in scored if cv[0] <= best_cost + 1e-6]
            most = max(cv[1] for cv, d in near)
            ties = [d for cv, d in near if cv[1] == most]
            best = ties[len(ties) // 2]
            used = cost(best)[1]
            if used < 0.5 * len(blocks): warn.append(f"only {used} of {len(blocks)} blocks matched")
            self.gpu_offset = round(best + c, 1)
            self.gpu_align = f"heap fit (mean fps diff {best_cost:.2f}, {used} blocks)" + (f"; warning: {', '.join(warn)}" if warn else "")
            off = best + c
            return [(e - g[0] / 1000.0 + off, e + off, g) for e, g in zip(ends, self.gpu)]
        # stderr: anchor the GPU clock's end at the last window, then shift up to +-7.5 s to the most negative busy/fps
        # correlation. If no shift is better than another (too few pairs, flat fps or busy), stay at the end: shift 0.
        base = self.windows[-1].t - ends[-1]
        def corr(s):
            pairs = []
            for e, g in zip(ends, self.gpu):
                t = e + base + s
                w = next((x for x in self.windows if x.t - 5.0 <= t <= x.t and x.kind == "play"), None)
                if w: pairs.append((g[1] / g[0], w.fps))
            if len(pairs) < 6: return 0.0
            xs, ys = [p[0] for p in pairs], [p[1] for p in pairs]
            mx, my = st.mean(xs), st.mean(ys)
            sx = sum((x - mx) ** 2 for x in xs) ** .5; sy = sum((y - my) ** 2 for y in ys) ** .5
            return sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / (sx * sy) if sx and sy else 0.0
        shifts = [-7.5 + 0.5 * i for i in range(31)]
        cs = {s: corr(s) for s in shifts}
        low = min(cs.values())
        if max(cs.values()) - low < 1e-9:
            s, how = 0.0, "no fit, end-aligned"
        elif low >= 0:
            # review of #65: no shift gives a negative correlation (an edge shift with too few pairs reads 0.0, which
            # would otherwise win against positive ones): stay at the end
            s, how = 0.0, "no negative correlation, end-aligned"
        else:
            s = min((x for x in shifts if cs[x] <= low + 1e-9), key=abs); how = f"corr {low:.2f}"
        # review of #65: name where the lines came from; a heap.log run with too few frame blocks to fit lands here too
        src = "stderr" if self.gpu_source != "heap.log" else "heap.log (under 6 frame blocks, no fit)"
        self.gpu_offset, self.gpu_align = round(base + s, 1), f"{src}, end-anchored ({how})"
        return [(e - g[0] / 1000.0 + base + s, e + base + s, g) for e, g in zip(ends, self.gpu)]

    # ---- views ---------------------------------------------------------------------------------------------
    def play(self, regime=None):
        return [w for w in self.windows if w.kind == "play" and (regime is None or w.regime == regime)]

    def hitches(self, threshold_ms=100.0, relative=True):
        """Windows holding a long frame, each with a likely cause (what else happened in it).

        relative=False is the rule before 4 Dec 2026, unchanged: play windows whose worst frame is >= threshold_ms;
        cause "shaders built in play" (pipeline_ms >= 50), else "GPU thread behind" (fence >= 20 ms/frame), else
        "unattributed".

        relative=True (default since 4 Dec 2026; revised after review of #66):
        - a hitch is a frame >= threshold_ms AND >= 2x the window's mean frame without that worst frame (the worst
          frame no longer raises its own bar), so a 71 ms-a-frame stretch whose frames reach 100 ms isn't hitchy, but a
          280 ms frame in an 8 fps window is;
        - windows labelled "load" (a 5 s line can't tell a stall from a short load such as a door) are reported when
          they have a frame >= 500 ms and >= 20 frames, with the cause "stall or short load (frame >= 500 ms)";
        - "GPU thread behind": the wait >= 100 ms/frame, or >= 20 ms and >= 1.5x the usual wait, the usual being the
          median of the play windows within 60 s either side (>= 3 of them), else of the run's play windows (>= 3),
          else 20 ms. Under full wait every window waits ~40 ms, so a fixed 20 ms named no cause.
        """
        if not relative:
            out = []
            for w in self.windows:
                if w.kind != "play" or w.worst_ms < threshold_ms:
                    continue
                if w.pipeline_ms >= 50:
                    cause = f"shaders built in play ({w.pipelines}, {w.pipeline_ms:.0f} ms)"
                elif w.fence_ms >= 20:
                    cause = "GPU thread behind (fence wait >= 20 ms/frame)"
                else:
                    cause = "unattributed"
                out.append({"t": w.t, "worst_ms": w.worst_ms, "fps": w.fps, "cause": cause, "kind": w.kind})
            return out
        play = [w for w in self.windows if w.kind == "play"]
        run_usual = st.median(w.fence_ms for w in play) if len(play) >= 3 else None

        def usual(w):
            near = [x.fence_ms for x in play if abs(x.t - w.t) <= 60]
            if len(near) >= 3: return st.median(near)
            return run_usual if run_usual is not None else 20.0

        out = []
        for w in self.windows:
            stall_or_load = w.kind == "load" and w.frames >= 20 and w.worst_ms >= 500
            if w.kind != "play" and not stall_or_load:
                continue
            mean_wo = (w.frames * w.mean_ms - w.worst_ms) / (w.frames - 1) if w.frames > 1 else w.mean_ms
            if w.worst_ms < max(threshold_ms, 2.0 * mean_wo):
                continue
            if w.pipeline_ms >= 50:
                cause = f"shaders built in play ({w.pipelines}, {w.pipeline_ms:.0f} ms)"
            elif stall_or_load:
                cause = "stall or short load (frame >= 500 ms)"
            elif w.fence_ms >= 100 or (w.fence_ms >= 20 and w.fence_ms >= 1.5 * usual(w)):
                cause = "GPU thread behind (fence well above the usual wait)"
            else:
                cause = "unattributed"
            out.append({"t": w.t, "worst_ms": w.worst_ms, "fps": w.fps, "cause": cause, "kind": w.kind})
        return out

    def summary(self):
        def agg(ws, key):
            v = [getattr(w, key) for w in ws if getattr(w, key) is not None]
            return round(st.mean(v), 2) if v else None
        play = self.play()
        out = {"run": self.name, "build": self.build, "firmware": self.firmware, "era": self.era,
               "menu": self.menu, "marks": [round(t, 1) for t, _ in self.marks],
               "flights": self.flights,
               "door_s": self.door_t, "gpu_align": self.gpu_align, "gpu_offset_s": self.gpu_offset,
               "author": self.meta.get("author"), "route": (self.meta.get("route") or {}).get("script"),
               "play_windows": len(play), "play_fps": agg(play, "fps"),
               "worst_ms": max((w.worst_ms for w in play), default=None),
               "pipelines_in_play": sum(w.pipelines for w in play),
               "pipeline_ms_in_play": round(sum(w.pipeline_ms for w in play)),
               "regimes": {}, "hitches": self.hitches(), "has": {
                   "split": bool(self.split), "gpu_time": bool(self.gpu), "svcprof": bool(self.svcprof),
                   "guard": bool(self.guard), "back_calls": bool(self.backcalls), "vitals": bool(self.vitals)}}
        for ph in ("standing", "walking"):
            ws = [w for w in play if w.phase == ph]
            out[ph] = {"windows": len(ws), "fps": agg(ws, "fps"),
                       "heavy_share": round(sum(w.regime == "heavy" for w in ws) / len(ws), 2) if ws else None}
        if self.tc_created:
            walk_t = [w.t for w in play if w.phase == "walking"]
            sel = [x for x in self.tc_created if walk_t and walk_t[0] - 5 <= x[0]] or self.tc_created
            up = [x for x in self.tc_uploads if walk_t and walk_t[0] - 5 <= x[0]] or self.tc_uploads
            out["texture_churn_per_600_frames"] = {
                "created": round(st.mean(x[1] for x in sel)), "deleted": round(st.mean(x[2] for x in sel)),
                "uploads": round(st.mean(x[1] for x in up)) if up else None,
                "upload_mib": round(st.mean(x[2] for x in up)) if up else None,
                "scope": "walking" if walk_t else "whole run"}
        if self.vitals:
            ws = {r: [w for w in play if w.regime == r] for r in ("light", "queued", "mid", "heavy")}
            def vit(regime_windows, key):
                sel = [v[key] for v in self.vitals for w in regime_windows
                       if key in v and w.t - 5 < v["t"] <= w.t]
                return round(st.mean(sel), 2) if sel else None
            out["vitals"] = {r: {k: vit(ws[r], k) for k in ("fps", "present_wait_ms", "back_busy_ms_s",
                                                              "front_wait_ms_s", "gpu_busy_ms_s", "ring_kwords_s")}
                             for r in ws}
            out["vitals"]["seconds"] = len(self.vitals)
        if self.timeline_file:
            out["timeline"] = self.timeline_file
        if self.margins:
            out["memory"] = {"out_of_memory_events": sum(1 for x in self.margins if x[1] > 0),
                             "out_of_memory_max_mib": max(x[1] for x in self.margins),
                             "lines": len(self.margins)}
        if self.live_phases:
            groups = {}
            for ph in self.live_phases:
                groups.setdefault(ph["label"], []).append(ph["fps"])
            out["live_phases"] = {k: {"phases": len(v), "fps": round(st.mean(v), 2)} for k, v in groups.items()}
        for r in ("light", "queued", "mid", "heavy"):
            ws = self.play(r)
            out["regimes"][r] = {
                "windows": len(ws), "share": round(len(ws) / len(play), 2) if play else None,
                "fps": agg(ws, "fps"), "frame_ms": round(1000 / agg(ws, "fps"), 1) if ws else None,
                "fence_ms": agg(ws, "fence_ms"), "back_busy_ms": agg(ws, "back_busy_ms_per_frame"),
                "front_waited_ms": agg(ws, "front_waited_ms_per_frame"),
                "ring_kwords": agg(ws, "ring_kwords_per_frame"), "gpu_ms": agg(ws, "gpu_ms_per_frame"),
                "gpu_busy_pct": agg(ws, "gpu_busy_pct")}
        if self.guard:
            g = [x for x in self.guard if x[0] > (play[0].t if play else 0)]
            if g:
                out["guard"] = {"copies_per_5s": round(st.mean(x[1] for x in g)), "pool_peak": max(x[2] for x in g),
                                "pool_size": g[0][3], "pool_full": sum(x[4] for x in g)}
        return out


def load(folder):
    return Run(folder)


# ---- CLI ---------------------------------------------------------------------------------------------------
def _fmt(v, nd=1):
    return "-" if v is None else (f"{v:.{nd}f}" if isinstance(v, float) else str(v))


def main(argv):
    if len(argv) < 2 or argv[0] not in ("summary", "windows", "json", "families"):
        print(__doc__)
        return 2
    cmd, runs = argv[0], [a for a in argv[1:] if not a.startswith("--")]
    if cmd == "summary":
        print(f"{'run':30s} {'build':10s} {'era':9s} {'stand':>5s} {'walk':>5s} | {'light':>9s} {'queued':>9s} "
              f"{'mid':>9s} {'heavy':>9s} | {'back/hv':>7s} {'gpu/hv':>6s} {'worst':>5s} {'shaders':>7s}")
        for path in runs:
            s = load(path).summary()
            rg = s["regimes"]
            cell = lambda r: f"{_fmt(rg[r]['fps'])}x{rg[r]['windows']}"
            print(f"{s['run'][:30]:30s} {_fmt(s['build'])[:10]:10s} {s['era'][:9]:9s} "
                  f"{_fmt(s['standing']['fps']):>5s} {_fmt(s['walking']['fps']):>5s} | "
                  f"{cell('light'):>9s} {cell('queued'):>9s} {cell('mid'):>9s} {cell('heavy'):>9s} | "
                  f"{_fmt(rg['heavy']['back_busy_ms']):>7s} {_fmt(rg['heavy']['gpu_ms']):>6s} "
                  f"{_fmt(s['worst_ms'], 0):>5s} {s['pipelines_in_play']:>7d}")
    elif cmd == "windows":
        run = load(runs[0])
        rows = []
        for w in run.windows:
            d = asdict(w)
            d["drains"] = ";".join(f"{k}={v[0]}ms/{v[1]}" for k, v in sorted(w.drains.items()))
            rows.append(d)
        if "--csv" in argv:
            wr = csv.DictWriter(sys.stdout, fieldnames=list(rows[0].keys()) if rows else ["t"])
            wr.writeheader()
            wr.writerows(rows)
        else:
            for d in rows:
                print(f"{d['t']:7.1f} {d['kind']:4s} {d['phase'][:5]:5s} {d['regime']:6s} fps {d['fps']:5.1f} fence {d['fence_ms']:5.1f} "
                      f"worst {d['worst_ms']:6.1f} back {_fmt(d['back_busy_ms_per_frame']):>5s} "
                      f"gpu {_fmt(d['gpu_ms_per_frame']):>5s} ring {_fmt(d['ring_kwords_per_frame']):>5s}k "
                      f"shaders {d['pipelines']}")
    elif cmd == "json":
        print(json.dumps(load(runs[0]).summary(), indent=1))
    elif cmd == "families":
        run = load(runs[0])
        for k, n in sorted(run.families.items(), key=lambda x: -x[1]):
            print(f"{n:7d} {k}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
