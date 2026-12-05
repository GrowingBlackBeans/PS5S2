"""Corpus read, step 2: the STK's eglog parser over every unique run (4 Dec 2026).

    python3 -I corpus_read.py runs-found.tsv OUTDIR [--jobs 8]

For every run in runs-found.tsv without a dup_of: eglog.load(run).summary() and .windows, plus which instrument
families the run carries (eglog's `families`). Writes OUTDIR/corpus.csv (one row a run) and OUTDIR/windows.csv.gz
(one row a 5 s window, with the run's id, and `hitch`: 1 when eglog's `Run.hitches()` names the window, with its
`hitch_cause`; the rule is eglog's own, not repeated here). Reads only; the parsing is eglog's own (the STK's eglog/eglog.py;
where it is: evalconfig.py).
"""
import csv, gzip, json, sys, pathlib, traceback
from dataclasses import asdict
from multiprocessing import Pool
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import evalconfig  # noqa: E402
evalconfig.use_eglog()
import eglog  # noqa: E402

SWITCH = {  # 4 Dec v2: an instrument is "on" when its switch is set in env.txt AND its proof line is in the logs
    'split': ('EDEN_NX2_SPLIT_WAITS', 'GPU split per second'), 'profile': ('EDEN_NX2_GPU_PROFILE', 'GPU thread per second'),
    'gputime': ('EDEN_GPU_TIME', 'EDEN_GPU_TIME wall_ms'), 'vitals': ('EDEN_GBB_VITALS', 'EDEN_GBB_VITALS'),
    'listwait': ('EDEN_UP_LISTWAIT_STATS', 'EDEN_UP_LISTWAIT_STATS reader in'), 'gpupass': ('EDEN_UP_GPU_PASS_TIME', 'EDEN_GPU_PASS '),
}


def _texts(path):
    import gzip
    out = []
    for n in ('eden_log.txt', 'heap.log', 'stderr.log'):
        for p in (pathlib.Path(path) / n, pathlib.Path(path) / (n + '.gz')):
            if p.exists():
                try: out.append((gzip.open(p, 'rt', errors='replace') if p.suffix == '.gz' else open(p, errors='replace')).read())
                except Exception: pass
                break
    return '\n'.join(out)


def one(row):
    src, rid, path = row[0], row[1], row[2]
    out = {'source': src, 'id': rid, 'path': path}
    try:
        r = eglog.load(path); s = r.summary(); fams = r.families
        out.update(build=s.get('build'), era=s.get('era'), worst_ms=s.get('worst_ms'),
                   standing_fps=s['standing']['fps'], walking_fps=s['walking']['fps'],
                   pipelines=s.get('pipelines_in_play'), windows=len(r.windows))
        env = {}
        if (pathlib.Path(path) / 'env.txt').exists():
            env = dict(l.split('=', 1) for l in (pathlib.Path(path) / 'env.txt').read_text(errors='replace').splitlines() if '=' in l and l[:1].isalpha())
        logs = _texts(path)
        for k, (sw, proof) in SWITCH.items():
            out['sw_' + k] = int(env.get(sw, '0') not in ('', '0'))
            out['has_' + k] = int(proof in logs)
        for reg, v in s['regimes'].items():
            for m in ('fps', 'windows', 'back_busy_ms', 'gpu_ms', 'fence_ms'):
                if m in v: out[f'{reg}_{m}'] = v[m]
        hits = {round(h['t'], 3): h['cause'] for h in s['hitches']}   # eglog's rule (review of #67: not a copy of it)
        wins = []
        for w in r.windows:
            d = asdict(w); d.pop('drains', None); d['id'] = rid; d['source'] = src; d['path'] = path
            c = hits.get(round(w.t, 3)); d['hitch'] = int(c is not None); d['hitch_cause'] = c or ''
            wins.append(d)
        return out, wins, None
    except Exception:
        out['error'] = traceback.format_exc().strip().split('\n')[-1][:200]
        return out, [], out['error']


def main():
    tsv, outdir = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
    jobs = int(sys.argv[sys.argv.index('--jobs') + 1]) if '--jobs' in sys.argv else 8
    rows = [l.rstrip('\n').split('\t') for l in tsv.read_text().splitlines()]
    rows = [r for r in rows if r[3] == 'True' and not r[5]]
    runs, wins, errs = [], [], 0
    with Pool(jobs) as p:
        for i, (o, w, e) in enumerate(p.imap_unordered(one, rows, chunksize=4)):
            runs.append(o); wins += w; errs += bool(e)
            if i % 200 == 0: print(f'{i}/{len(rows)} read, {errs} errors', file=sys.stderr, flush=True)
    keys = sorted({k for o in runs for k in o}, key=lambda k: (k not in ('source', 'id', 'path', 'build', 'era'), k))
    with open(outdir / 'corpus.csv', 'w', newline='') as f:
        wr = csv.DictWriter(f, fieldnames=keys); wr.writeheader(); wr.writerows(runs)
    wk = sorted({k for w in wins for k in w})
    with gzip.open(outdir / 'windows.csv.gz', 'wt', newline='') as f:
        wr = csv.DictWriter(f, fieldnames=wk); wr.writeheader(); wr.writerows(wins)
    print(f'{len(runs)} runs, {len(wins)} windows, {errs} errors', file=sys.stderr)


if __name__ == '__main__':
    main()
