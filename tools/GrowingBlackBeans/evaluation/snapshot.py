"""Step 1 of the evaluation pipeline: one corpus snapshot through the STK (4 Dec 2026).

    STK_ALPHA_ENV=<the alpha's env.txt> python3 -I snapshot.py [--pkg DIR] [--name YYYY-MM-DD-N]

Writes $EVAL_DIR/snapshots/<name>/: runs-found.tsv, corpus.csv, windows.csv.gz, scores.csv, corpus-joined.csv,
content-dups.txt, digests.tsv, places.csv, groups.csv, frame-split.csv, stk-audit.md and manifest.json. Every step
reads logs only through the STK (eglog.py, stk_index.py, memfree.py where present) or GHB's frame_split.py; the scripts
here do bookkeeping (find, de-duplicate, place, group). Fetch the GHB clone yourself first; the manifest records its
commit. Settings (GHB, EVAL_PKG, EVAL_DIR, the STK folders): evalconfig.py; --pkg overrides EVAL_PKG.
"""
import datetime, hashlib, json, os, pathlib, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent
if '--pkg' in sys.argv:
    os.environ['EVAL_PKG'] = sys.argv[sys.argv.index('--pkg') + 1]
sys.path.insert(0, str(HERE))
import evalconfig as C  # noqa: E402
PKG, GHB, EGLOG, STKD, EV = C.PKG, C.GHB, C.EGLOG_DIR, C.STK_DIR, C.eval_dir()
ALPHA = C.ALPHA_ENV
if not ALPHA or not ALPHA.exists():
    sys.exit('set STK_ALPHA_ENV to the control build\'s env.txt (the scorer needs it)')
day = datetime.date.today().isoformat()
name = sys.argv[sys.argv.index('--name') + 1] if '--name' in sys.argv else next(
    f'{day}-{i}' for i in range(1, 99) if not (EV / f'snapshots/{day}-{i}').exists())
OUT = EV / 'snapshots' / name
OUT.mkdir(parents=True, exist_ok=False)
env = dict(os.environ, STK_ALPHA_ENV=str(ALPHA), GHB=str(GHB), EVAL_DIR=str(EV))
py = [sys.executable, '-I']
roots = [str(GHB / 'runs')] + ([str(PKG)] if PKG else [])


def step(label, args, stdout=None):
    print(f'== {label}', flush=True)
    r = subprocess.run(args, cwd=OUT, env=env, stdout=stdout or subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if r.returncode: sys.exit(f'{label} failed:\n{r.stderr[-2000:]}')
    return (r.stdout or '').strip()


with open(OUT / 'runs-found.tsv', 'w') as f:
    step('find every run folder', py + [str(HERE / 'enumerate.py'), str(GHB)] + ([str(PKG)] if PKG else []), stdout=f)
step('eglog over every distinct run', py + [str(HERE / 'corpus_read.py'), 'runs-found.tsv', '.', '--jobs', '8'])
step('the STK scorer', py + [str(STKD / 'stk_index.py'), '--roots'] + roots + ['--alpha-env', str(ALPHA), '--out', 'scores.csv'])
step('join', py + [str(HERE / 'join.py')])
step('content duplicates', py + [str(HERE / 'content_dups.py')])
step('places and groups', py + [str(HERE / 'analyze.py')])
step('frame_split cross-check', py + [str(HERE / 'run_frame_split.py')])
step('STK audit', py + [str(HERE / 'stk_audit.py'), '.', 'stk-audit.md'])


def sha(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()[:16]


stk_files = [EGLOG / 'eglog.py', EGLOG / 'memfree.py', STKD / 'stk_score.py', STKD / 'stk_index.py', STKD / 'runfolder.py',
             STKD / 'windows.json', STKD / 'route_check.py']
tools = {f'{p.parent.name}/{p.name}': sha(p) for p in stk_files if p.exists()}
tools.update({f'evaluation/{p.name}': sha(p) for p in sorted(HERE.glob('*.py'))})
tools['GHB tools/Vampinity/anatomy/frame_split.py'] = sha(GHB / 'tools/Vampinity/anatomy/frame_split.py')
dig = [l.split('\t') for l in (OUT / 'digests.tsv').read_text().splitlines()]
dups = set((OUT / 'content-dups.txt').read_text().split())
found = (OUT / 'runs-found.tsv').read_text().splitlines()
manifest = {
    'name': name, 'made': datetime.datetime.now().isoformat(timespec='seconds'),
    'ghb_commit': subprocess.run(['git', '-C', str(GHB), 'rev-parse', '--short=12', 'HEAD'], capture_output=True, text=True).stdout.strip(),
    'counts': {'folders_found': len(found), 'read_by_eglog': len(dig), 'content_copies': len(dups),
               'distinct_runs': len(dig) - len(dups)},
    'tools_sha256_16': tools,
    'runs_digest': hashlib.sha256(''.join(sorted(f'{k}\t{h}\n' for k, h in dig if k not in dups)).encode()).hexdigest()[:16],
}
(OUT / 'manifest.json').write_text(json.dumps(manifest, indent=1) + '\n')
print(json.dumps(manifest['counts']), 'ghb', manifest['ghb_commit'], '->', OUT)
