"""Read D0, 9c's docked baseline (sessions/2026-12-07/findings/9C-DESIGN.md, step 1), 7 Dec 2026.

    python3 -I d0-read.py PKG D0_RESULT STK [HANDHELD_RESULT]

D0_RESULT: the runner's auto-...-d0-01-08 folder. HANDHELD_RESULT (default: L5's batch): handheld controls on the same
build, env and route, for the side-by-side. Prints, per start and as ranges, the four things D0 answers:
  1. the store: the boot (ws2's name, reused, known, left to prepare, own records, TPC);
  2. crashes: how it ended, and the crash kind from the last lines (the 1080p buffer refusal, a lost memory wait);
  3. the room: the scorer's numbers (refusals, the black MiB, time under 16 MiB, worst stall, load, field walk) and the
     after-black window, docked against handheld (reported; D0 calls nothing);
  4. guards: the reach check's texts (22 Nov), and every EDEN_ log key that appears docked but in no handheld control.
Reads only.
"""
import collections, pathlib, re, statistics as st, sys

P, D, STK = (pathlib.Path(x).expanduser() for x in sys.argv[1:4])
H = pathlib.Path(sys.argv[4]).expanduser() if len(sys.argv) > 4 else P / 'automation/batch-l5/auto-20261207-071018-l5-01-32'
sys.path.insert(0, str(P / 'sessions/2026-11-22/findings/phase4')); sys.path.insert(0, str(STK))
import batch_kit as K, stk_score  # noqa: E402

GUARDS = {'heap rescue': r'EDEN_HEAP_RESCUE requests', 'bad-alloc backstop': r'EDEN_UP_GPU_BADALLOC where=',
          'driver pipeline, no memory': r'No memory for the driver to build a pipeline', 'upload refused': r'Upload refused: \d+ bytes',
          'cache kept whole': r'the file is kept whole', 'pipeline OOM retry': r'(?i)pipeline.*(recovered|retry failed)',
          'descriptor pool retry': r'(?i)descriptor pool', 'lent under floor': r'EDEN_UP_JIT_LEND_UNDER_FLOOR mode 2: [1-9]\d* refused pieces asked',
          '1080p buffer refused': r'EDEN_GRAPHICS_MEMORY asked once more: result -2', 'lost memory wait': r'outcome=lost'}
KEY = re.compile(r'^(EDEN_[A-Z0-9_]+|RADV_[A-Z0-9_]+)')


def lines(d):
    out = []
    for f in ('stderr.log', 'eden_log.txt', 'heap.log'):
        p = d / f
        if p.exists(): out += p.read_text(errors='replace').split('\n')
    for c in sorted(d.glob('crash-*')):   # a crash copy's logs hold its last seconds
        if c.is_file(): out += c.read_text(errors='replace').split('\n')
    return out


def read(d):
    r = stk_score.score_run(d, str(P / 'alpha-T186/PPSA98515/env.txt'))
    x = K.row(P, d, STK)
    L = lines(d)
    return dict(name=d.name.split('-', 1)[1], boot={k: r.get(k) for k in K.STORE_BOOT}, end=r['survival_result'], x=x,
                guards={g: sum(bool(re.search(rx, l)) for l in L) for g, rx in GUARDS.items()},
                keys=collections.Counter(m.group(1) for l in L if (m := KEY.match(l))))


runs = lambda R, pat: [read(d) for d in sorted((d for d in R.iterdir() if d.is_dir() and re.match(rf'run\d+-{pat}', d.name)),
                                               key=lambda d: int(re.match(r'run(\d+)', d.name).group(1)))]
dk, hh = runs(D, r'd0-docked-C\d'), runs(H, r'runM1L5-\d\d-C\d+')
assert dk, f'no run<k>-d0-docked-C<n> folder in {D}'
print(f'D0: {len(dk)} docked starts; handheld side: {len(hh)} L5 controls ({H.name})\n')
print('1. THE STORE')
for r in dk: print(f"  {r['name']}: {r['boot']}")
ok = [r for r in dk if (r['boot']['shader_store'], r['boot']['store_state'], r['boot']['left_to_prepare']) == ('prep_5093ab9e', 'reused', 0)]
print(f"  ws2 reused with 0 left: {len(ok)} of {len(dk)}" + ('' if len(ok) == len(dk) else '  <- step 2 needs a docked store first (design)'))
print('\n2. CRASHES')
for r in dk:
    kind = [g for g in ('1080p buffer refused', 'lost memory wait') if r['guards'][g]] if r['end'] != 'completed' else []
    print(f"  {r['name']}: {r['end']}" + (f" ({', '.join(kind) or 'kind not seen in the logs'})" if r['end'] != 'completed' else ''))
n_bad = sum(r['end'] != 'completed' for r in dk)
print(f"  {len(dk) - n_bad} of {len(dk)} completed; handheld L5 controls {sum(r['end'] == 'completed' for r in hh)} of {len(hh)}")
print('  -> step 2 base: ' + ('the control env (7 or 8 of 8 completed)' if len(dk) == 8 and n_bad <= 1 else
                              'the control env plus the pair on both sides (2 or more of 8 did not complete)' if n_bad >= 2 else 'not decided: fewer than 8 starts back'))
print('\n3. THE ROOM (docked vs handheld; reported)')
for k in (*K.NUMS, 'awin'):
    a = [r['x'][k] for r in dk if r['x'].get(k) is not None]; b = [r['x'][k] for r in hh if r['x'].get(k) is not None]
    f = lambda v: (f'{min(v):g}-{max(v):g} (median {st.median(v):g}, n {len(v)})' if v else 'none')
    print(f"  {K.LABELS.get(k, k):26} docked {f(a)}   handheld {f(b)}")
print('\n4. GUARDS (the reach check\'s texts, starts with any, and lines)')
for g in GUARDS:
    a = [r['guards'][g] for r in dk]; b = [r['guards'][g] for r in hh]
    print(f"  {g:28} docked {sum(v > 0 for v in a)}/{len(a)} starts ({sum(a)} lines)   handheld {sum(v > 0 for v in b)}/{len(b)} ({sum(b)})")
seen_h = set().union(*(r['keys'] for r in hh)) if hh else set()
new = collections.Counter()
for r in dk:
    for k in r['keys']:
        if k not in seen_h: new[k] += 1
print('  log keys docked but in no handheld control: ' + (', '.join(f'{k} ({n} of {len(dk)} starts)' for k, n in new.most_common()) or 'none'))
