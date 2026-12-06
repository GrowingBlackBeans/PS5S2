"""Step 0 of the evaluation pipeline: audit the STK's smooth and stable readers (4 Dec 2026).

    python3 -I stk_audit.py SNAPSHOT_DIR OUT.md [--sample 60]

SNAPSHOT_DIR holds a snapshot's scores.csv (stk_index.py), corpus-joined.csv and content-dups.txt. For each smooth or
stable number: its coverage over the distinct runs, by era; then, on a fixed random sample (seed 4), a cross-check
against a second reader that shares no code with the scorer:
  refusals            scorer graphics_refusals  against a raw count of 'EDEN_GRAPHICS_MEMORY ... was refused' lines up to script_done (the scorer's window)
  largest free block  scorer driver minimum     against memfree.py (STK) after the load
  worst after black   scorer                    against eglog's windows after the line-92 mark
  crash, survival     scorer crash_class/end    against the runner's own result.json, where there is one
Reads only; writes OUT.md.
"""
import csv, gzip, json, pathlib, random, re, subprocess, sys, statistics as st, collections
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import evalconfig  # noqa: E402
evalconfig.use_eglog()
import eglog  # noqa: E402
from snapshot_lib import era  # noqa: E402

MEMFREE = str(evalconfig.MEMFREE)  # optional: the cross-check is skipped when the toolkit has no memfree.py
SMOOTH = ['worst_frame_ms', 'worst_after_black_ms', 'hitch_ms_per_min', 'game_speed', 'flashes_per_min']
STABLE = ['graphics_refusals', 'refused_pool_events', 'largest_free_block_min_mib', 'largest_free_block_driver_min_mib',
          'seconds_under_16_mib', 'radv_oom_events', 'load_s', 'survival_result', 'crash_class']


def text(p):
    p = pathlib.Path(p)
    for n in (p, p.with_suffix(p.suffix + '.gz')):
        if n.exists():
            return (gzip.open(n, 'rt', errors='replace') if n.suffix == '.gz' else open(n, errors='replace')).read()
    return ''


def has(v): return v not in ('', None, 'None')


def main():
    snap, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
    n = int(sys.argv[sys.argv.index('--sample') + 1]) if '--sample' in sys.argv else 60
    dup = set((snap / 'content-dups.txt').read_text().split()) if (snap / 'content-dups.txt').exists() else set()
    runs = [r for r in csv.DictReader(open(snap / 'corpus-joined.csv')) if r['path'] not in dup]
    sc = {r['run_path']: r for r in csv.DictReader(open(snap / 'scores.csv'))}
    for r in runs: r['_s'] = sc.get(r['path'], {}); r['_era'] = era(r)[0]
    L = [f'# STK audit: smooth and stable readers ({len(runs)} distinct runs)', '',
         'Coverage: how many distinct runs the scorer gives a value for, by era (A alpha, B later 01.219.028, C 01.219.9xx, '
         'D earlier, E unidentified).', '', '| Number | Kind | All | A | B | C | D | E | Source(s) |', '|---|---|---|---|---|---|---|---|---|']
    for kind, cols in (('smooth', SMOOTH), ('stable', STABLE)):
        for c in cols:
            hv = [r for r in runs if has(r['_s'].get(c))]
            by = collections.Counter(r['_era'] for r in hv)
            srck = next((k for k in (c + '_source', c.rsplit('_', 1)[0] + '_source', c.split('_')[0] + '_source') if k in (runs[0]['_s'] or {})), None)
            src = collections.Counter(r['_s'].get(srck, '') for r in hv).most_common(2) if srck else []
            L.append(f"| `{c}` | {kind} | {len(hv)} | " + ' | '.join(str(by.get(e, 0)) for e in 'ABCDE') + ' | ' +
                     '; '.join(f'{s} ({k})' for s, k in src) + ' |')
    rnd = random.Random(4)
    # 1. refusals
    pool = [r for r in runs if has(r['_s'].get('graphics_refusals'))]; samp = rnd.sample(pool, min(n, len(pool)))
    agree = 0; bad = []
    for r in samp:
        ls = text(pathlib.Path(r['path']) / 'stderr.log').split('\n')
        cut = next((i for i, l in enumerate(ls) if 'EDEN_TEST script_done' in l), len(ls))   # the scorer counts to the script's end
        raw = sum(1 for l in ls[:cut] if l.startswith(('EDEN_GRAPHICS_MEMORY an image was refused:', 'EDEN_GRAPHICS_MEMORY a buffer was refused:')))
        s = int(float(r['_s']['graphics_refusals']))
        agree += raw == s
        if raw != s: bad.append(f"{r['id']}: scorer {s}, raw {raw}")
    L += ['', '## Cross-checks on a sample', '', f'**Graphics refusals:** {agree} of {len(samp)} equal to a raw line count up to script_done (the scorer stops 10 s after it).'] + [f'- {b}' for b in bad[:8]]
    # 2. largest free block
    pool = [r for r in runs if has(r['_s'].get('largest_free_block_driver_min_mib'))]; samp = rnd.sample(pool, min(n, len(pool)))
    ok = tot = 0; bad = []
    if not pathlib.Path(MEMFREE).exists():
        samp = []; bad.append(f'skipped: no memfree.py in {evalconfig.EGLOG_DIR.name}/ (set EVAL_EGLOG_DIR to a toolkit that has it)')
    for r in samp:
        p = subprocess.run([sys.executable, '-I', MEMFREE, 'show', r['path'], '--json'], capture_output=True, text=True)
        try: j = json.loads(p.stdout)['runs'][0]; low = (j.get('low') or {}).get('available_mib')
        except Exception: low = None
        if low is None: continue
        tot += 1; s = float(r['_s']['largest_free_block_driver_min_mib'])
        if abs(s - low) <= 16: ok += 1
        else: bad.append(f"{r['id']}: scorer {s:.0f}, memfree after the load {low} ({r['_s'].get('memory_window', '')})")
    L += ['', f'**Largest free block (driver):** {ok} of {tot} within 16 MiB of memfree.py after the load.'] + [f'- {b}' for b in bad[:8]]
    # 3. worst after the black
    pool = [r for r in runs if has(r['_s'].get('worst_after_black_ms'))]; samp = rnd.sample(pool, min(n, len(pool)))
    ok = tot = 0; bad = []
    for r in samp:
        err = text(pathlib.Path(r['path']) / 'stderr.log')
        m = re.search(r'wait_met line=92 at=([\d.]+)', err); g = re.search(r'EDEN_GUEST_START[^\d]*([\d.]+)', err)
        if not m: continue
        try: R = eglog.load(r['path'])
        except Exception: continue
        mark = float(m.group(1)) + (float(g.group(1)) if g else 0.0)
        ws = [w.worst_ms for w in R.windows if w.t > mark]
        if not ws: continue
        tot += 1; s = float(r['_s']['worst_after_black_ms'])
        if s in ws or abs(s - max(ws)) <= 1: ok += 1
        else: bad.append(f"{r['id']}: scorer {s:.0f}, eglog max after the mark {max(ws):.0f}")
    L += ['', f'**Worst frame after the black:** {ok} of {tot} match a window eglog reads after the mark.'] + [f'- {b}' for b in bad[:8]]
    # 4. crash and survival against the runner's record
    rr = [r for r in runs if (pathlib.Path(r['path']) / 'runner-result.json').exists() or (pathlib.Path(r['path']) / 'result.json').exists()]
    cm = sm = tot = 0; bad = []
    for r in rr:
        f = pathlib.Path(r['path']) / 'runner-result.json'
        if not f.exists(): f = pathlib.Path(r['path']) / 'result.json'
        try: j = json.loads(f.read_text())
        except Exception: continue
        tot += 1; crash = j.get('ending') == 'crash'
        sc_crash = (r['_s'].get('crash_class') or '').startswith('crash_file') or 'crash' in (r['_s'].get('end_kind') or '')
        cm += crash == sc_crash
        sd = j.get('ending') == 'script_end'; ssd = r['_s'].get('survival_result') in ('survived', 'script_done', 'completed') or 'script_done' in (r['_s'].get('survival_source') or '')
        sm += sd == ssd
        if sd != ssd: bad.append(f"{r['id']}: survival: runner {j.get('ending')}, scorer {r['_s'].get('survival_result')}")
        if crash != sc_crash: bad.append(f"{r['id']}: runner {j.get('ending')}, scorer {r['_s'].get('crash_class')} / {r['_s'].get('end_kind')}")
    L += ['', f'**Crash:** {cm} of {tot} runner-run starts agree with the scorer. **Survival (script done):** {sm} of {tot}.'] + [f'- {b}' for b in bad[:8]]
    # 5. eglog's window-level smoothness, coverage
    w_ok = sum(1 for r in runs if int(r.get('windows') or 0) > 0)
    L += ['', f'**Window-level smoothness (eglog):** {w_ok} distinct runs carry 5 s lines with a 1% low and a worst frame. '
          '`Run.hitches()` (since #66) names a window when a frame is 100 ms or more and 2x the window\'s mean without '
          'that frame, and reports stall windows (a frame of 500 ms or more, 20+ frames): windows, not frames.']
    out.write_text('\n'.join(L) + '\n'); print('\n'.join(L))


if __name__ == '__main__':
    main()
