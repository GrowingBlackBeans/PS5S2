"""eglog probes.py (moved into the STK 4 Dec 2026 from batch I1's own reader, unchanged in logic): readers
for three log-only instruments of the alpha (1 Dec 2026). Formats from the alpha T186 source (rebuilt tree).

    python3 -I probes.py pairs RUN       EDEN_UP_CPU_PAIR_PROBE=1: the CPU round-trip table (heap.log, the app's stdout)
    python3 -I probes.py listwait RUN    EDEN_UP_LISTWAIT_STATS=1: the front ("reader") by state, on the field walk
    python3 -I probes.py shape RUN       EDEN_UP_GPU_PASS_TIME=1: game speed, frame bins, load census
    python3 -I probes.py passes RUN      EDEN_UP_GPU_PASS_TIME=1: GPU time a frame, by pass bucket
    python3 -I probes.py --test          each reader on lines built from the source's own format strings
    Add --assume-field to read a folder without script.txt as the field route (without it, no places).

Windows (TECHNICAL.md, the field route): the field walk is from `wait_met line=46` + 8 s to `wait_met line=92`; "after
the black" is the scorer's (below), ending where the scorer's play ends. stderr's `at=` marks are on the script's clock;
like stk_score.py, they are moved to the app clock (eden_log's [t] stamps) by adding eden_log's `EDEN_GUEST_START`
stamp (review of #66: it was looked for in stderr, so the offset was always 0 and the windows sat early by the guest start's stamp, which depends on the run). A line is in a window when its stamp is; the 10 s and 600-present lines describe the time before them.
Prints facts only; the calls are BATCH-I1-RULES.md's.
"""
import bisect, gzip, hashlib, json, pathlib, re, statistics as st, sys

ASSUME_FIELD = False   # --assume-field: read a folder without script.txt as the field route
FIELD_ROUTE = {'fe9a3ed5049b', 'c4fada64155f'}   # sha1[:12] of the field route's script (the scorer's windows.json)


def _read(d, name):
    """A run file, plain or packed (.gz), as text; '' if absent (review of #66: packed runs are all .gz)."""
    for p in (d / name, d / (name + '.gz')):
        if p.exists():
            return (gzip.open(p, 'rt', errors='replace') if p.suffix == '.gz' else open(p, errors='replace')).read()
    return ''

STAMP = re.compile(r'^\[\s*([\d.]+)\]')
GUEST_START = re.compile(r'^\[\s*([\d.]+)\].*EDEN_GUEST_START')   # stk_score.py's GUEST_START_RE


def marks(d, assume_field=None):
    """The field route's places on the app clock (review of #66):
    - the route is checked first: script.txt's fingerprint must be the field route's, else no places (route=other);
      a folder without script.txt is marked route=unchecked and gets no places unless assume_field (--assume-field);
    - walk: 8 s after the route's line 46 to line 92;
    - after: the scorer's after-the-black window, from 70 s after the load's lowest 5 s line (looked for within 45 s
      of the last 55+ fps line after line 92, among the lines up to play end, as the scorer cuts first) to the
      scorer's play end: script_done + 10 s (stk_score.py), else the log's end, as the scorer. It used to start at
      line 92 and so took in the load;
    - black: line 92 to the same end, the load and what follows, for the load census.
    - All on the app clock: `at=` + eden_log's EDEN_GUEST_START stamp, as the scorer does."""
    script = _read(d, 'script.txt')
    route = 'unchecked' if not script else ('field' if hashlib.sha1(script.encode()).hexdigest()[:12] in FIELD_ROUTE else 'other')
    if assume_field is None: assume_field = ASSUME_FIELD
    if route == 'other' or (route == 'unchecked' and not assume_field):
        return dict(walk=None, after=None, black=None, route=route)
    L = _read(d, 'stderr.log').split('\n')
    EL = _read(d, 'eden_log.txt').split('\n')
    # review of #66: the guest start is in eden_log ("[   3.975193] ... EDEN_GUEST_START"), read as the scorer reads it
    gs = next((float(m.group(1)) for l in EL[:3000] if (m := GUEST_START.match(l))), 0.0)
    mark = lambda key: next((float(m.group(1)) + gs for l in L if key in l + ' ' and (m := re.search(r'at=([\d.]+)', l))), None)
    a46, a92 = mark('wait_met line=46 '), mark('wait_met line=92 ')
    done = mark('EDEN_TEST script_done ')
    # the scorer's play_end: script_done + 10 s, where test-quit ends a run; without script_done, the log's end
    end = done + 10.0 if done is not None else next((float(m.group(1)) for l in reversed(EL) if (m := STAMP.match(l))), None)
    after = None
    if a92 is not None and end is not None:
        E = [(float(m.group(1)), float(m.group(2))) for l in EL if (m := APP5.match(l)) and float(m.group(1)) <= end]
        fast = [e for e in E if e[0] > a92 and e[1] >= 55]
        if fast:
            cand = [e for e in E if fast[-1][0] < e[0] <= fast[-1][0] + 45]
            if cand: after = (min(cand, key=lambda e: e[1])[0] + 70, end)
    black = (a92, end) if a92 is not None and end is not None else None   # from the gate: the load itself, then play
    return dict(walk=(a46 + 8, a92) if a46 is not None and a92 is not None else None, after=after, black=black, route=route)


def stamped(d, pat):
    out = []
    for l in _read(d, 'eden_log.txt').split('\n'):
        if pat in l and (m := STAMP.match(l)): out.append((float(m.group(1)), l))
    return out


def inside(rows, w): return [r for r in rows if w and w[0] <= r[0] <= w[1]]


def pairs(d):
    H = _read(d, 'heap.log').split('\n')
    head = next((l for l in H if l.startswith('EDEN_UP_CPU_PAIR_PROBE cpus=')), None)
    if head is None: return dict(ok=False, why='no EDEN_UP_CPU_PAIR_PROBE line in heap.log')
    cpus = [int(c) for c in re.search(r'cpus=([\d,]+)', head).group(1).split(',')]
    aborted = re.search(r'aborted=(\d)', head).group(1) == '1'
    T = {}
    for l in H:
        if m := re.match(r'EDEN_UP_CPU_PAIRS cpu=(\d+) rt_ns=(\S+)', l):
            T[int(m.group(1))] = [None if v in ('-', '-1') else int(v) for v in m.group(2).split(',')]
    kind = lambda ns: None if ns is None else 'sibling' if ns < 60 else 'one CCX' if ns < 200 else 'across CCXs'
    env = _read(d, 'env.txt')
    place = dict(re.findall(r'(\w+)=([\d,]+)', (re.search(r'^EDEN_PS5_PLACE=(.*)$', env, re.M) or [None, ''])[1]))
    fb = None
    if 'GPU' in place and 'GPUBack' in place:
        f, b = int(place['GPU'].split(',')[0]), int(place['GPUBack'].split(',')[0])
        if f in T and b in cpus: v = T[f][cpus.index(b)]; fb = dict(front=f, back=b, rt_ns=v, kind=kind(v))
    groups, seen = [], set()   # CPUs grouped by "one CCX or closer" to the first CPU of each group
    for c in cpus:
        if c in seen or c not in T: continue
        g = [c] + [o for i, o in enumerate(cpus) if o != c and T[c][i] is not None and T[c][i] < 200]
        groups.append(sorted(set(g))); seen |= set(g)
    return dict(ok=not aborted and len(T) == len(cpus), aborted=aborted, cpus=cpus, table=T, front_back=fb, groups=groups)


READER = re.compile(r'EDEN_UP_LISTWAIT_STATS reader in ([\d.]+) s: working ([\d.]+) ms .*?stopped for the recorder ([\d.]+) ms '
                    r'\((\d+) waits; ([\d.]+) ms while parsing lists, ([\d.]+) ms for other commands\), blocked on the chip in list '
                    r'copy reads ([\d.]+) ms, idle ([\d.]+) ms')
ENTRIES = re.compile(r'EDEN_UP_LISTWAIT_STATS in ([\d.]+) s, (\d+) presents: (\d+) list entries through the copy path, (\d+) waited \((\d+) blocking')


def listwait(d):
    M = marks(d); R = inside([(t, READER.search(l)) for t, l in stamped(d, 'EDEN_UP_LISTWAIT_STATS reader in')], M['walk'])
    E = inside([(t, ENTRIES.search(l)) for t, l in stamped(d, 'EDEN_UP_LISTWAIT_STATS in ')], M['walk'])
    R = [(t, m) for t, m in R if m]; E = [(t, m) for t, m in E if m]
    if not R: return dict(ok=False, why='no reader lines in the field walk', route=M['route'])
    secs = sum(float(m.group(1)) for _, m in R)
    per_s = lambda g: round(sum(float(m.group(g)) for _, m in R) / secs, 1)
    pres = sum(int(m.group(2)) for _, m in E)
    out = dict(ok=True, route=M['route'], lines=len(R), seconds=round(secs, 1), ms_per_s=dict(working=per_s(2), stopped_for_recorder=per_s(3),
               blocked_on_chip=per_s(7), idle=per_s(8)), recorder_waits=sum(int(m.group(4)) for _, m in R))
    if pres: out['blocked_on_chip_ms_per_present'] = round(sum(float(m.group(7)) for _, m in R) / pres, 2)
    if E: out['entries'] = dict(through_copy=sum(int(m.group(3)) for _, m in E), waited=sum(int(m.group(4)) for _, m in E),
                               blocking=sum(int(m.group(5)) for _, m in E), presents=pres)
    return out


SPEED = re.compile(r'presents game speed ([\d.]+): game ([\d.]+) s in ([\d.]+) s')
BINS = re.compile(r'presents shape: frames in 16.7 ms bins: <16.7 (\d+) \| <33.3 (\d+) \| <50 (\d+) \| <66.7 (\d+) \| <83.3 (\d+) \| <100 (\d+) \| >=100 (\d+)')
LOADS = re.compile(r'EDEN_UP_LOAD_CENSUS ([\d.]+) s: ([^:]+): (\d+) \(([\d.]+)/s\), (\d+) MiB, (\d+) distinct, (\d+) seen again')


def shape(d):
    M = marks(d); out = dict(ok=True, route=M['route'])
    sp = [(t, SPEED.search(l)) for t, l in stamped(d, 'presents game speed')]
    none = [l for _, l in stamped(d, 'presents game speed: ')]
    if none and not any(m for _, m in sp): return dict(ok=False, why=none[0].split('game speed: ', 1)[1][:90], route=M['route'])
    for name, w in (('walk', M['walk']), ('after_black', M['after'])):
        S = [m for t, m in inside(sp, w) if m]
        if S: out[f'game_speed_{name}'] = round(sum(float(m.group(2)) for m in S) / sum(float(m.group(3)) for m in S), 3)
        B = [m for t, m in inside([(t, BINS.search(l)) for t, l in stamped(d, 'presents shape:')], w) if m]
        if B: out[f'frame_bins_{name}'] = [sum(int(m.group(k)) for m in B) for k in range(1, 8)]
    L = [m for t, m in inside([(t, LOADS.search(l)) for t, l in stamped(d, 'EDEN_UP_LOAD_CENSUS')], M['black']) if m]   # the load census counts from the black (the load itself)
    by = {}
    for m in L:
        s = by.setdefault(m.group(2).strip(), dict(events=0, MiB=0, again=0)); s['events'] += int(m.group(3)); s['MiB'] += int(m.group(5)); s['again'] += int(m.group(7))
    out['loads_after_black'] = by
    if not any(k.startswith('game_speed') for k in out): out['ok'] = False; out['why'] = 'no game-speed line in either window'
    return out


VF = re.compile(r'EDEN_VULKAN_FRAME frames=\d+ seconds=([\d.]+) fps=([\d.]+)')
APP5 = re.compile(r'^\[\s*([\d.]+)\].*nx2:vi2 5 s: \d+ frames, ([\d.]+) fps')
PASS = re.compile(r'EDEN_GPU_PASS wall_ms=([\d.]+) frames=(\d+) gpu_ms=([\d.]+) busy_ms=([\d.]+) .*failed=(\d)')
BUCKET = re.compile(r'EDEN_GPU_PASS_BUCKET (\S+) mib=(\d+) gpu_ms=([\d.]+) per_frame_ms=[\d.]+ share=[\d.]+% passes=(\d+) per_frame=[\d.]+ draws=(\d+)')


def heap_clock(d):
    """heap.log lines carry no time. Its EDEN_VULKAN_FRAME lines come every ~5 s with their own length; their start is
    fitted to the app's 5 s fps lines (eden_log, the app's clock) by the smallest mean fps difference. Returns
    (offset_s, mean_fps_error, lines matched) and each heap.log line's time (that of the frame line before it)."""
    H = _read(d, 'heap.log').split('\n')
    E = [(float(m.group(1)), float(m.group(2))) for l in _read(d, 'eden_log.txt').split('\n') if (m := APP5.match(l))]
    vf = [(i, float(m.group(1)), float(m.group(2))) for i, l in enumerate(H) if (m := VF.match(l))]
    if not vf or not E: return None, [None] * len(H)
    cum, c = [], 0.0
    for _, s, _ in vf: c += s; cum.append(c)
    et = [e[0] for e in E]
    # review of #66: the whole plausible range (not 0-120 s), a bisect lookup (not a scan), and the middle of tied best
    # shifts (not the earliest)
    lo_k, hi_k = int((et[0] - cum[-1] - 10) * 10), int((et[-1] + 10) * 10)
    scored = []
    for k in range(lo_k, hi_k + 1):
        t0, err, gap, n = k / 10, 0.0, 0.0, 0
        for c, (_, _, f) in zip(cum, vf):
            x = t0 + c; i = bisect.bisect_left(et, x)
            near = min((E[j] for j in (i - 1, i) if 0 <= j < len(E)), key=lambda e: abs(e[0] - x))
            if abs(near[0] - x) < 1.5: err += abs(near[1] - f); gap += abs(near[0] - x); n += 1
        if n >= max(10, len(vf) // 2): scored.append(((round(err / n, 3), round(gap / n, 2)), t0, n))
    best = None
    if scored:
        top = min(s[0] for s in scored); ties = [s for s in scored if s[0] == top]; m = ties[len(ties) // 2]
        best = (m[1], m[0][0], m[2], m[0])
    if best is None: return None, [None] * len(H)
    best = best[:3]
    t, times, j = None, [], 0
    for i in range(len(H)):
        while j < len(vf) and vf[j][0] <= i: t = best[0] + cum[j]; j += 1
        times.append(t)
    return best, times


def passes(d):
    fit, times = heap_clock(d)
    H = _read(d, 'heap.log').split('\n'); route = marks(d)['route']
    if not any(l.startswith('EDEN_GPU_PASS ') for l in H):
        fail = next((l for l in H if l.startswith('EDEN_GPU_PASS failed=')), None)
        return dict(ok=False, why=fail or 'no EDEN_GPU_PASS line in heap.log', route=route)
    if fit is None: return dict(ok=False, why='heap.log could not be placed on the app clock', route=route)
    M = marks(d); out = dict(ok=True, route=M['route'], clock_fit=dict(offset_s=fit[0], mean_fps_error=fit[1], windows=fit[2]))
    for name, w in (('walk', M['walk']), ('after_black', M['after'])):
        frames = gpu = 0.0; by = {}; cur = False
        for t, l in zip(times, H):
            if m := PASS.match(l):
                cur = t is not None and w is not None and w[0] <= t <= w[1] and m.group(5) == '0'
                if cur: frames += int(m.group(2)); gpu += float(m.group(3))
            elif cur and (m := BUCKET.match(l)):
                b = by.setdefault(m.group(1), dict(gpu_ms=0.0, passes=0, draws=0, mib=int(m.group(2))))
                b['gpu_ms'] += float(m.group(3)); b['passes'] += int(m.group(4)); b['draws'] += int(m.group(5))
        if frames:
            out[name] = dict(frames=int(frames), gpu_ms_per_frame=round(gpu / frames, 2),
                             buckets=sorted(([k, round(v['gpu_ms'] / frames, 2), round(100 * v['gpu_ms'] / gpu, 1) if gpu else 0, v['mib']]
                                             for k, v in by.items()), key=lambda r: -r[1])[:10])
    if 'walk' not in out: out['ok'] = False; out['why'] = 'no pass report inside the field walk'
    return out


def test():
    import tempfile
    d = pathlib.Path(tempfile.mkdtemp())
    (d / 'stderr.log').write_text('[EglantinePS5] test: EDEN_TEST wait_met line=46 at=80.0 score=100\n'
                                  '[EglantinePS5] test: EDEN_TEST wait_met line=92 at=150.0 score=-1\n'
                                  '[EglantinePS5] test: EDEN_TEST script_end line=102 at=450.0\n'
                                  '[EglantinePS5] test: EDEN_TEST script_done at=450.0\n')
    (d / 'env.txt').write_text('EDEN_PS5_PLACE=CPUCore_4=0/CPUCore_0=1/GPU=6/GPUBack=8/VulkanWorker=10,11\n')
    (d / 'heap.log').write_text('EDEN_UP_CPU_PAIR_PROBE cpus=0,1,6,7,8 aborted=0\n'
                                'EDEN_UP_CPU_PAIRS cpu=0 rt_ns=-,30,110,105,320\nEDEN_UP_CPU_PAIRS cpu=1 rt_ns=30,-,108,104,318\n'
                                'EDEN_UP_CPU_PAIRS cpu=6 rt_ns=110,108,-,28,330\nEDEN_UP_CPU_PAIRS cpu=7 rt_ns=105,104,28,-,325\n'
                                'EDEN_UP_CPU_PAIRS cpu=8 rt_ns=320,318,330,325,-\n')
    lw = lambda t, a, b, c, e: (f'[{t:12.6f}] HW.GPU <Info> video_core/gpu_split.cpp:1021:ReportListWait: EDEN_UP_LISTWAIT_STATS reader in 10.0 s: '
                                f'working {a} ms (parsing lists, waits taken out), stopped for the recorder {b} ms (12 waits; 1.0 ms while parsing '
                                f'lists, 2.0 ms for other commands), blocked on the chip in list copy reads {c} ms, idle {e} ms (waiting for command '
                                'lists from the game, polls of parked channels, other commands\' own work)\n'
                                f'[{t:12.6f}] HW.GPU <Info> video_core/gpu_split.cpp:1005:ReportListWait: EDEN_UP_LISTWAIT_STATS in 10.0 s, 150 presents: '
                                '150 list entries through the copy path, 140 waited (140 blocking copy reads); entry waits by length: x\n')
    sp = lambda t, g, w: (f'[{t:12.6f}] Service <Info> core/hle/service/nx2_gsv.h:2565:LogShapeAndGameSpeed: nx2:vi2 last 600 presents shape: frames '
                          'in 16.7 ms bins: <16.7 0 | <33.3 10 | <50 200 | <66.7 300 | <83.3 80 | <100 8 | >=100 2\n'
                          f'[{t:12.6f}] Service <Info> core/hle/service/nx2_gsv.h:2578:LogShapeAndGameSpeed: nx2:vi2 last 600 presents game speed '
                          f'{g/w:.3f}: game {g:.2f} s in {w:.2f} s of the routine\'s clock; 590 calls seen (10 presents without one, 0 gaps that '
                          'look like more than one call), 590 on the smoothed step, 0 gaps capped at 50 ms, smoothed step mean 55.0 ms (own step taken as 33.3 ms)\n')
    ld = lambda t: (f'[{t:12.6f}] Kernel.SVC <Info> common/nx2_load_census.h:127:Report: EDEN_UP_LOAD_CENSUS 10.0 s: file reads: 40 (4.0/s), 12 MiB, '
                    '30 distinct, 10 seen again within 60 s (5 distinct), 0 untracked; top: a x2 (+1 again)\n')
    # the guest starts at 4 s on the app clock: every stderr mark moves 4 s later (review of #66)
    (d / 'eden_log.txt').write_text('[    4.000000] Frontend <Info> headless/main.cpp:2394:main: EDEN_GUEST_START the test script\'s clock starts here\n'
                                    + lw(100, 300.0, 100.0, 120.0, 480.0) + lw(110, 320.0, 90.0, 130.0, 460.0) + lw(200, 1.0, 1.0, 1.0, 997.0)
                                    + sp(120, 30.0, 33.0) + sp(300, 35.0, 36.0) + ld(200) + ld(210)
                                    # the load after line 92: a fast stretch, then its low point; "after" starts 70 s later (240 s)
                                    + '[  160.000000] Service <Info> x: nx2:vi2 5 s: 300 frames, 60.0 fps, mean 16 ms\n'
                                    + '[  170.000000] Service <Info> x: nx2:vi2 5 s: 5 frames, 1.0 fps, mean 999 ms\n')
    assert marks(d) == dict(walk=None, after=None, black=None, route='unchecked')   # no script.txt: no places by default
    global ASSUME_FIELD; ASSUME_FIELD = True
    M = marks(d)   # walk: 80+4+8 to 150+4; after: the low point (170) + 70 to script_done + 4 + 10
    assert M['walk'] == (92.0, 154.0) and M['after'] == (240.0, 464.0) and M['black'] == (154.0, 464.0) and M['route'] == 'unchecked', M
    p = pairs(d); assert p['ok'] and p['front_back'] == dict(front=6, back=8, rt_ns=330, kind='across CCXs'), p
    assert p['groups'] == [[0, 1, 6, 7], [8]], p['groups']
    l = listwait(d); assert l['lines'] == 2 and l['ms_per_s'] == dict(working=31.0, stopped_for_recorder=9.5, blocked_on_chip=12.5, idle=47.0), l
    assert l['blocked_on_chip_ms_per_present'] == 0.83 and l['entries']['blocking'] == 280, l
    s = shape(d); assert s['route'] == 'unchecked' and s['game_speed_walk'] == round(30 / 33, 3) and s['game_speed_after_black'] == round(35 / 36, 3), s
    assert s['frame_bins_walk'] == [0, 10, 200, 300, 80, 8, 2] and s['loads_after_black']['file reads'] == dict(events=80, MiB=24, again=20), s
    (d / 'script.txt').write_text('not the field route\n'); assert marks(d)['route'] == 'other' and marks(d)['walk'] is None
    (d / 'script.txt').unlink()
    # without script_done the play end is the log's end, as the scorer's; a 1 fps line past play end isn't the load's low point
    st_ = (d / 'stderr.log').read_text(); (d / 'stderr.log').write_text(st_.replace('[EglantinePS5] test: EDEN_TEST script_done at=450.0\n', ''))
    el = (d / 'eden_log.txt').read_text()
    (d / 'eden_log.txt').write_text(el + '[  500.000000] Service <Info> x: nx2:vi2 5 s: 150 frames, 30.0 fps, mean 33 ms\n')
    assert marks(d)['after'] == (240.0, 500.0), marks(d)
    (d / 'stderr.log').write_text(st_)
    (d / 'eden_log.txt').write_text(el + '[  176.000000] Service <Info> x: nx2:vi2 5 s: 2 frames, 0.5 fps, mean 999 ms\n')
    assert marks(d)['after'] == (246.0, 464.0)   # inside play end, the lower line wins
    (d / 'eden_log.txt').write_text(el.replace('[  170.000000]', '[  470.000000]').replace('[  160.000000]', '[  465.000000]'))
    assert marks(d)['after'] is None, marks(d)   # the fast stretch and its low point lie past play end (464): cut first
    (d / 'eden_log.txt').write_text(el)
    (d / 'eden_log.txt').write_text(''); assert shape(d)['route'] == 'unchecked'; (d / 'eden_log.txt').write_text(el)
    (d / 'heap.log').write_text(''); assert not pairs(d)['ok']
    # passes: app 5 s lines every 5 s from 20 s; heap.log frame lines whose first window ends at 25 s (offset 20)
    app = ''.join(f'[{20 + 5 * k:12.6f}] Service <Info> nx2_gsv.h:2426:PresentClientBuffer: nx2:vi2 5 s: 90 frames, {15 + (k * 7919 % 97) / 20:.2f} fps, mean 55 ms\n'
                  for k in range(1, 90))
    (d / 'eden_log.txt').write_text(app)
    heap = []
    for k in range(1, 90):
        heap.append(f'EDEN_VULKAN_FRAME frames=90 seconds=5.000000 fps={15 + (k * 7919 % 97) / 20:.3f} worst_ms=80.0 total=1 not_shown=0 clock_hz=60.0')
        heap.append('EDEN_GPU_PASS wall_ms=5000.0 frames=90 gpu_ms=3600.0 busy_ms=3400.0 stamps=900 out_of_order=0 marks_in_pass=0 failed=0')
        heap.append('EDEN_GPU_PASS_BUCKET rt_1920x1080_B8G8R8A8_s1 mib=8 gpu_ms=2700.0 per_frame_ms=30.00 share=75.0% passes=90 per_frame=1.00 draws=9000 per_frame=100.0 clears=0 per_frame=0.00')
        heap.append('EDEN_GPU_PASS_BUCKET astc_decode mib=0 gpu_ms=900.0 per_frame_ms=10.00 share=25.0% passes=40 per_frame=0.44 draws=0 per_frame=0.0 clears=0 per_frame=0.00')
    (d / 'heap.log').write_text('\n'.join(heap) + '\n')
    g = passes(d); assert g['ok'] and g['clock_fit']['offset_s'] == 20.0 and g['clock_fit']['mean_fps_error'] == 0, g['clock_fit']
    assert g['walk']['gpu_ms_per_frame'] == 40.0 and g['walk']['buckets'][0][:3] == ['rt_1920x1080_B8G8R8A8_s1', 30.0, 75.0], g['walk']
    print('probes: pairs, listwait, shape and passes pass on lines built from the source formats')


if __name__ == '__main__':
    a = sys.argv[1:]
    if '--assume-field' in a: ASSUME_FIELD = True; a.remove('--assume-field')
    if a == ['--test']: test()
    else: print(json.dumps({'pairs': pairs, 'listwait': listwait, 'shape': shape, 'passes': passes}[a[0]](pathlib.Path(a[1])), indent=1))
