"""One runner result into batch I1's folders, in the shape batch_kit.py reads.

    python3 -I import-run.py PKG RESULT_FOLDER       (RESULT_FOLDER = the runner's auto-... folder, from the stick)
    python3 -I import-run.py PKG RESULT_FOLDER runM1I1-NN-.. ...   only those starts (27 Nov: the rest are listed, not read)

For each run<k>-runM1I1-NN-... inside it, the logs go FLAT into PKG/runM1I1-NN-... (eden_log.txt, stderr.log,
heap.log, boot-trace.txt, any crash-* and mkw-vma-* files). The batch folder's own env.txt, script.txt and
declared.json stay as they are; the runner's copies go beside them as env.runner.txt and script.runner.txt, its
result.json as runner-result.json, and the batch's own logs (batch.log, warm.log, summary.md, plan.json,
warm-note.json) as runner-*. Checks everything first and writes nothing if any check fails: the folder must exist
and have no stderr.log yet, the env that ran must be the folder's env (apart from EDEN_TEST_SCRIPT, which names the
runner's own copy of the route), and the route must be the same bytes.
"""
import hashlib, pathlib, re, shutil, sys

P = pathlib.Path(sys.argv[1]).expanduser()
R = pathlib.Path(sys.argv[2]).expanduser()
ONLY = set(sys.argv[3:])
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))  # automation/: state-check's rule
import importlib.util  # noqa: E402
_sc = importlib.util.spec_from_file_location('state_check', pathlib.Path(__file__).resolve().parent.parent / 'state-check.py')
state_check = importlib.util.module_from_spec(_sc); _sc.loader.exec_module(state_check)


def settings(p): return [l for l in p.read_text().split('\n') if re.match('[A-Z]', l)]
def noscript(ls): return [l for l in ls if not l.startswith('EDEN_TEST_SCRIPT=')]
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()


LOGS = re.compile(r'(eden_log\.txt|stderr\.log|heap\.log|boot-trace\.txt|crash-.*|mkw-vma-.*|.*\.old\.txt)$')
runs = sorted(d for d in R.iterdir() if d.is_dir() and re.match(r'run\d+-runM1I1-\d\d-', d.name))
assert runs, f'no run<k>-runM1I1-... folder in {R}'
if ONLY:
    names = {d.name.split('-', 1)[1] for d in runs}
    assert ONLY <= names, f'not in this result: {sorted(ONLY - names)}'
    for d in runs:
        if d.name.split('-', 1)[1] not in ONLY:
            print(f'{d.name.split("-", 1)[1]}: not asked for, left out')
    runs = [d for d in runs if d.name.split('-', 1)[1] in ONLY]
jobs = []
for s in runs:
    name = s.name.split('-', 1)[1]
    d = P / name
    assert 'try1' not in name, name
    assert d.is_dir() and (d / 'declared.json').exists(), f'{name}: no batch folder at {d}'
    assert not (d / 'stderr.log').exists(), f'{name}: already has a stderr.log; nothing written'
    # 4 Dec: compare as sets: the runner writes the arm's line before EDEN_TEST_BOOT, the folder has it last (12 of 18
    # arm starts, same lines). Order only matters when a key is set twice, so that is refused instead.
    ran, ours = noscript(settings(s / 'env.txt')), noscript(settings(d / 'env.txt'))
    for ls in (ran, ours):
        keys = [l.split('=', 1)[0] for l in ls]
        assert len(keys) == len(set(keys)), f"{name}: a key is set twice: {sorted({k for k in keys if keys.count(k) > 1})}"
    assert sorted(ran) == sorted(ours), f"{name}: the env that ran is not this folder's env"
    assert sha(s / 'script.txt') == sha(d / 'script.txt'), f'{name}: the route that ran differs'
    # 27 Nov: the process must have booted the env the runner wrote (L7's second sitting read another env.txt:
    # every start booted script=field-to-past-field.txt, the runner's notes said so, and nothing refused it).
    import json
    want = [l.split('=', 1)[1] for l in settings(s / 'env.txt') if l.startswith('EDEN_TEST_SCRIPT=')]
    marks = json.loads((s / 'result.json').read_text()).get('test_marks', []) if (s / 'result.json').exists() else []
    booted = re.findall(r'script=(\S+)', marks[0]) if marks else []
    assert want and booted and booted[0] == want[0], f"{name}: the process booted script {booted[:1]}, the runner's env names {want[:1]}: it did not read the runner's env.txt"
    # 27 Nov: a start in the FAST state (L7's redo, starts 1-14) doesn't count for any batch (state-check.py).
    _script, ring, fps, _gate, state = state_check.check(str(s))
    assert state != 'FAST', f'{name}: FAST state (field {ring:.0f}k ring words, {fps:.1f} fps): it does not count'
    files = [f for f in s.iterdir() if f.is_file() and LOGS.match(f.name)]
    assert any(f.name == 'stderr.log' for f in files), f'{name}: the runner has no stderr.log for it'
    jobs.append((s, d, files))
for s, d, files in jobs:
    for f in files:
        shutil.copy2(f, d / f.name)
    shutil.copy2(s / 'env.txt', d / 'env.runner.txt')
    shutil.copy2(s / 'script.txt', d / 'script.runner.txt')
    if (s / 'result.json').exists():
        shutil.copy2(s / 'result.json', d / 'runner-result.json')
    for b in ('batch.log', 'warm.log', 'summary.md', 'plan.json', 'warm-note.json'):
        if (R / b).exists():
            shutil.copy2(R / b, d / f'runner-{b}')
    print(f'{d.name}: {", ".join(sorted(f.name for f in files))} (+ env.runner.txt, script.runner.txt, runner-*)')
