"""One runner result into batch C's folders, in the shape batch_kit.py reads.

    python3 -I import-run.py PKG RESULT_FOLDER       (RESULT_FOLDER = the runner's auto-... folder, from the stick)

For each run<k>-runM1C-NN-... inside it, the logs go FLAT into PKG/runM1C-NN-... (eden_log.txt, stderr.log,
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


def settings(p): return [l for l in p.read_text().split('\n') if re.match('[A-Z]', l)]
def noscript(ls): return [l for l in ls if not l.startswith('EDEN_TEST_SCRIPT=')]
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()


LOGS = re.compile(r'(eden_log\.txt|stderr\.log|heap\.log|boot-trace\.txt|crash-.*|mkw-vma-.*|.*\.old\.txt)$')
runs = sorted(d for d in R.iterdir() if d.is_dir() and re.match(r'run\d+-runM1C-\d\d-', d.name))
assert runs, f'no run<k>-runM1C-... folder in {R}'
jobs = []
for s in runs:
    name = s.name.split('-', 1)[1]
    d = P / name
    assert 'try1' not in name, name
    assert d.is_dir() and (d / 'declared.json').exists(), f'{name}: no batch folder at {d}'
    assert not (d / 'stderr.log').exists(), f'{name}: already has a stderr.log; nothing written'
    assert noscript(settings(s / 'env.txt')) == noscript(settings(d / 'env.txt')), f"{name}: the env that ran is not this folder's env"
    assert sha(s / 'script.txt') == sha(d / 'script.txt'), f'{name}: the route that ran differs'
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
