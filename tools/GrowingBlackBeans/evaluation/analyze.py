"""Corpus read, step 3 (4 Dec 2026): group eglog's windows by era, instruments and place, and summarise.

    python3 -I analyze.py            reads corpus-joined.csv, windows.csv.gz; writes places.csv, groups.csv, tables.md

Place: on scripted routes the scorer's own windows (stk_spans.py: field_walk, after_field, village, stops ...);
elsewhere eglog's play windows by its phase (standing / walking, hand-played routes) after the first 60 s.
Era: the build key from the scorer (alpha T186 = 01.219.028 built Nov 14 23:24:15), else eglog's build.
Instruments from each run's env.txt: EDEN_NX2_GPU_PROFILE (~20-25% cost: kept apart), frames ahead.
Per run: the median of each number over its windows in a place. Per group: the median over runs, and the quartiles.
Hitch window share: the share of a place's windows that eglog's `Run.hitches()` names (corpus_read.py's `hitch`
column): a frame >= 100 ms and >= 2x the window's mean without that frame, plus stall windows (a frame >= 500 ms,
20+ frames). Since #66; the rule lives in eglog only.
"""
import csv, gzip, pathlib, re, statistics as st, sys, collections, json
from multiprocessing import Pool
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import stk_spans  # noqa: E402
from snapshot_lib import era, cache_group, ALPHA_KEY  # noqa: E402

NUMS = ['fps', 'frame_ms', 'back_busy_ms_per_frame', 'front_waited_ms_per_frame', 'gpu_ms_per_frame', 'gpu_busy_pct',
        'fence_ms', 'ring_kwords_per_frame', 'low1_ms', 'worst_ms', 'back_share', 'gpu_share', 'front_wait_share']  # 4 Dec: + smooth


def env_of(path):
    for n in ('env.txt', 'env.runner.txt'):
        p = pathlib.Path(path) / n
        if p.exists():
            return dict(l.split('=', 1) for l in p.read_text(errors='replace').splitlines() if re.match(r'[A-Z][A-Z0-9_]*=', l))
    return {}


def span_job(r):
    try:
        res, got = stk_spans.spans(r['path'])
        return r['path'], {name: sel for name, (v, sel) in got.items() if sel}
    except Exception:
        return r['path'], {}


def main():
    runs = {r['path']: r for r in csv.DictReader(open('corpus-joined.csv'))}  # 4 Dec: keyed by path (id|source isn't unique)
    dup = set(pathlib.Path('content-dups.txt').read_text().split()) if pathlib.Path('content-dups.txt').exists() else set()
    runs = {k: r for k, r in runs.items() if k not in dup}  # 4 Dec: same 5 s lines = same run (content_dups.py)
    for r in runs.values():
        e = env_of(r['path'])
        r['era_group'] = era(r)
        r['profiled'] = e.get('EDEN_NX2_GPU_PROFILE', '0') not in ('', '0')
        r['ahead'] = e.get('EDEN_NX2_FRAMES_AHEAD', '')
        r['pass_probe'] = e.get('EDEN_UP_GPU_PASS_TIME', '') == '1'
    routed = [r for r in runs.values() if r['s_route_key']]
    with Pool(8) as p:
        spans = dict(p.map(span_job, routed, chunksize=4))
    t2place = {}
    for k, sp in spans.items():
        for name, ts in sp.items():
            for t in ts: t2place[(k, round(float(t), 2))] = name
    per = collections.defaultdict(lambda: collections.defaultdict(list))  # (run, place) -> num -> values
    regimes = collections.defaultdict(collections.Counter)
    hit = collections.defaultdict(lambda: [0, 0])   # windows, windows with a frame of 100 ms or more
    for w in csv.DictReader(gzip.open('windows.csv.gz', 'rt')):
        k = w['path']; r = runs.get(k)
        if not r or not w['fps'] or float(w['fps']) <= 0: continue
        t = float(w['t'])
        place = t2place.get((k, round(t, 2)))
        if place is None:
            if r['s_route_key'] or w['kind'] != 'play' or t < 60: continue
            place = 'hand:' + (w['phase'] or 'other')
        fps = float(w['fps']); d = {'fps': fps, 'frame_ms': 1000 / fps}
        for f in NUMS[2:10]:
            if w.get(f) not in (None, '', 'None'): d[f] = float(w[f])
        if 'back_busy_ms_per_frame' in d: d['back_share'] = d['back_busy_ms_per_frame'] / d['frame_ms']
        if 'gpu_ms_per_frame' in d: d['gpu_share'] = d['gpu_ms_per_frame'] / d['frame_ms']
        if 'front_waited_ms_per_frame' in d: d['front_wait_share'] = d['front_waited_ms_per_frame'] / d['frame_ms']
        for f, v in d.items(): per[(k, place)][f].append(v)
        # eglog's hitch rule as of #66, read from its own output (corpus_read.py), not re-implemented here
        if 'hitch' not in w: sys.exit('windows.csv.gz has no hitch column: re-run corpus_read.py (#67 review)')
        hit[(k, place)][0] += 1; hit[(k, place)][1] += w['hitch'] == '1'
        regimes[(k, place)][w['regime'] or 'none'] += 1
    rows = []
    for (k, place), d in per.items():
        r = runs[k]
        row = dict(id=r['id'], source=r['source'], path=r['path'], era_group=r['era_group'], route=r['s_route_key'] or 'hand-played',
                   place=place, profiled=r['profiled'], ahead=r['ahead'], eglog_era=r['era'], pass_probe=r['pass_probe'],
                   cache=cache_group(r), windows=len(d['fps']))
        for f in NUMS:
            if d.get(f): row[f] = round(st.median(d[f]), 3)
        row['hitch_window_share'] = round(hit[(k, place)][1] / hit[(k, place)][0], 3) if hit[(k, place)][0] else None
        rc = regimes[(k, place)]; n = sum(rc.values())
        for g in ('light', 'queued', 'mid', 'heavy', 'none'): row['reg_' + g] = round(rc[g] / n, 3)
        rows.append(row)
    keys = list(rows[0].keys()); keys += sorted({k for r in rows for k in r} - set(keys))
    with open('places.csv', 'w', newline='') as f:
        wr = csv.DictWriter(f, fieldnames=keys); wr.writeheader(); wr.writerows(rows)
    # smooth: share of a place's windows that eglog's Run.hitches() names (windows, not frames)
    groups = collections.defaultdict(list)
    for r in rows:
        groups[(r['era_group'], r['route'] if r['route'] in ('field-to-past-field', 'hand-played') else 'other scripted',
                r['place'], 'profiled' if r['profiled'] else 'clean', r['cache'])].append(r)  # v2: + cache
    out = []
    for g, rs in sorted(groups.items()):
        o = dict(era_group=g[0], route=g[1], place=g[2], instruments=g[3], cache=g[4], runs=len(rs))
        for f in NUMS + ['hitch_window_share', 'reg_light', 'reg_queued', 'reg_mid', 'reg_heavy']:
            v = [r[f] for r in rs if r.get(f) is not None]
            o[f + '_n'] = len(v)
            if v:
                q = st.quantiles(v, n=4) if len(v) > 1 else [v[0]] * 3
                o[f] = round(st.median(v), 2); o[f + '_q1'] = round(q[0], 2); o[f + '_q3'] = round(q[2], 2)
        out.append(o)
    keys = sorted({k for o in out for k in o}, key=lambda k: (['era_group', 'route', 'place', 'instruments', 'cache', 'runs'] + [k]).index(k))
    with open('groups.csv', 'w', newline='') as f:
        wr = csv.DictWriter(f, fieldnames=keys); wr.writeheader(); wr.writerows(out)
    print(len(rows), 'run-places;', len(out), 'groups;', sum(1 for s in spans.values() if s), 'routed runs placed of', len(routed))


if __name__ == '__main__':
    main()
