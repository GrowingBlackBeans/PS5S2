#!/usr/bin/env python3
"""guestcpu.py: the game's own CPU on the field walk, from heap.log's 5 s blocks, per start and arm against arm.

    python3 -I guestcpu.py PKG GLOB [--control C]     e.g.  guestcpu.py ~/Desktop/work/EglantinePS5-package 'runM19CF-*'

Ported from sessions/2026-12-08/findings/9c-read/guestcpu.py (the 9C read, 8 Dec) under the STK rule; same method:
- heap.log holds a 5 s block per EDEN_VULKAN_FRAME line, followed by EDEN_GUEST_RUN (tid=cpu_ms/n per guest thread)
  and EDEN_PERF_IDLE (the host's idle ms).
- The blocks don't carry eden_log's clock, so they are placed on eglog's 5 s windows by the fps sequence: the shift with
  the smallest mean fps gap (fps_gap printed; above ~1 fps the placement is suspect).
- Only blocks whose window lies in the field walk (stretch.py's 'walk') count. Per start: guest CPU ms a frame in all,
  in the main thread (t86) and in the two worker pools (t146-156, t157-162; LOGS.md's thread map), host idle ms a frame,
  and the walk's length in seconds (9C's q walks ran longer; walk_s lets a read check that).
- Each arm (the letter before the start's number in the folder name) is set against the control arm with an exact
  two-sided permutation p on the difference of means.
Run folders are found at PKG/GLOB and PKG/sessions/*/runs/GLOB (filed runs). Reads only. Standard library."""
import itertools
import pathlib
import re
import statistics as st
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

FRAME = re.compile(r'EDEN_VULKAN_FRAME frames=(\d+) seconds=([\d.]+) fps=([\d.]+)')
GROUPS = {'main_t86': {'86'}, 'poolA_t146-156': {str(i) for i in range(146, 157)},
          'poolB_t157-162': {str(i) for i in range(157, 163)}}   # LOGS.md thread map
KEYS = ['guest_ms_fr', 'idle_ms_fr'] + list(GROUPS) + ['walk_s']


def heap_blocks(lines):
    """heap.log lines -> [{frames, s, fps, guest: {tid: ms}, idle: ms}] in order."""
    blocks, cur = [], None
    for line in lines:
        g = FRAME.match(line)
        if g:
            cur = dict(frames=int(g.group(1)), s=float(g.group(2)), fps=float(g.group(3)))
            blocks.append(cur)
        elif cur and line.startswith('EDEN_GUEST_RUN '):
            cur['guest'] = {t: int(v.split('/')[0]) for t, v in (p.split('=') for p in line.split()[1:])}
        elif cur and line.startswith('EDEN_PERF_IDLE '):
            cur['idle'] = sum(int(p.split('=')[1]) for p in line.split()[1:])
    return blocks


def place(blocks, wins):
    """wins = [(t, fps)] in order. -> (shift k, mean fps gap): window i holds block i+k."""
    def gap(k):
        d = [abs(blocks[i + k]['fps'] - f) for i, (_, f) in enumerate(wins) if 0 <= i + k < len(blocks)]
        return st.mean(d) if d else 99.0
    if not blocks or not wins:
        return 0, 99.0
    best = min(range(-len(blocks) + 10, len(blocks)), key=gap)
    return best, gap(best)


def walk_cpu(blocks, wins, walk):
    """walk = (t0, t1) on eden_log's clock. -> dict of KEYS (per frame over the walk's blocks), blocks used, fps gap."""
    k, g = place(blocks, wins)
    w0, w1 = walk
    sel = [blocks[i + k] for i, (t, _) in enumerate(wins)
           if w0 <= t <= w1 and 0 <= i + k < len(blocks) and 'guest' in blocks[i + k]]
    fr = sum(b['frames'] for b in sel)
    m = dict.fromkeys(KEYS)
    m['walk_s'] = round(w1 - w0, 1)
    if fr:
        m['guest_ms_fr'] = sum(sum(b['guest'].values()) for b in sel) / fr
        m['idle_ms_fr'] = sum(b.get('idle', 0) for b in sel) / fr
        for name, ids in GROUPS.items():
            m[name] = sum(v for b in sel for t, v in b['guest'].items() if t in ids) / fr
    return m, len(sel), round(g, 2)


def perm(a, b):
    """Exact two-sided permutation p on the difference of means (4 v 12 is 1,820 splits)."""
    v, n = a + b, len(a)
    o, tot = abs(st.mean(a) - st.mean(b)), sum(v)
    k = c = 0
    for idx in itertools.combinations(range(len(v)), n):
        s = sum(v[j] for j in idx)
        c += 1
        k += abs(s / n - (tot - s) / (len(v) - n)) >= o - 1e-12
    return k / c


def arm_of(name):
    m = re.search(r'-([A-Z])\d+$', name)
    return m.group(1) if m else '?'


def main(argv):
    if len(argv) < 2 or argv[0].startswith('-'):
        print(__doc__)
        return 2
    import eglog
    import stretch
    pkg, glob = pathlib.Path(argv[0]).expanduser(), argv[1]
    ctl = argv[argv.index('--control') + 1] if '--control' in argv else 'C'
    dirs = sorted({*pkg.glob(glob), *pkg.glob('sessions/*/runs/' + glob)}, key=lambda p: p.name)
    rows = []
    for d in dirs:
        if not (d / 'heap.log').exists():
            print(f'{d.name}: no heap.log, left out')
            continue
        with open(d / 'heap.log', errors='replace') as f:
            blocks = heap_blocks(f)
        wins = [(w.t, w.fps) for w in eglog.load(str(d)).windows if w.fps]
        m, n, g = walk_cpu(blocks, wins, stretch.stretches(d)['walk'])
        rows.append((arm_of(d.name), d.name.split('-', 1)[1], n, g, m))
    if not rows:
        print('no run folders with heap.log matched')
        return 1
    fmt = lambda v: f'{v:8.2f}' if v is not None else '       -'
    print('run       blocks fps-gap  ' + '  '.join(KEYS))
    for _, name, n, g, m in rows:
        print(f'{name:9} {n:4} {g:6}   ' + '  '.join(fmt(m[k]) for k in KEYS))
    C = [m for q, *_, m in rows if q == ctl]
    for arm in sorted({q for q, *_ in rows} - {ctl}):
        X = [m for q, *_, m in rows if q == arm]
        print(f'arm {arm} ({len(X)}) against {len(C)} controls ({ctl})')
        for k in KEYS:
            a, b = [m[k] for m in X if m[k] is not None], [m[k] for m in C if m[k] is not None]
            if not a or not b:
                continue
            print(f'  {k:16} {arm} {st.median(a):7.2f} ({min(a):.2f}-{max(a):.2f})  {ctl} {st.median(b):7.2f} '
                  f'({min(b):.2f}-{max(b):.2f})  p {perm(a, b):.4f}')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
