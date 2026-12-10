"""Batch C start(s), and the waits probe after them as a runner plan (Vampinity's runner, PR 38 at 31ace18).

    python3 -I make-plan.py PKG FIRST [LAST]     writes c-FIRST[-LAST].json and field-to-past-field.txt here

Each test is one batch folder (runM1C-NN-...): its env.txt's settings lines, in order, without EDEN_TEST_BOOT and
EDEN_TEST_SCRIPT (the runner writes those itself; the title stays the same), its script.txt as the route. Nothing
else changes. The test's name is the folder's name, so the runner's folder is run<k>-<that name>.
Reads only; touches nothing outside this folder.
"""
import hashlib, json, pathlib, sys

P = pathlib.Path(sys.argv[1]).expanduser()
sys.path.insert(0, str(P / 'sessions/2026-11-22/findings/phase4'))
import batch_kit  # noqa: E402  the batch's own order, names and settings reader

first = int(sys.argv[2]); last = int(sys.argv[3]) if len(sys.argv) > 3 else first
HERE = pathlib.Path(__file__).resolve().parent
TITLE, SHA = '0400486024DEC000', 'c4fada64155f'
PROBE = 'runM1C-29-PROBE'
tests, script = [], None
for i, a, n, r in batch_kit.plan('C')[first - 1:last]:
    d = P / r
    lines = batch_kit.settings(d / 'env.txt')
    assert f'EDEN_TEST_BOOT={TITLE}' in lines, f'{r}: no EDEN_TEST_BOOT={TITLE}'
    env = [l for l in lines if not l.startswith(('EDEN_TEST_BOOT=', 'EDEN_TEST_SCRIPT='))]
    assert len(env) == len(lines) - 2, f'{r}: not exactly one EDEN_TEST_BOOT and one EDEN_TEST_SCRIPT'
    s = (d / 'script.txt').read_bytes()
    assert hashlib.sha1(s).hexdigest()[:12] == SHA, f'{r}: script is not {SHA}'
    assert script in (None, s)
    script = s
    tests.append({'name': r, 'title': TITLE, 'seconds': 1200, 'env': env, 'script': 'field-to-past-field.txt'})
# the waits probe goes last, after start 28, when the plan reaches it (make-probe.py writes its folder)
probe = P / PROBE
if last == len(batch_kit.plan('C')) and probe.is_dir():
    lines = batch_kit.settings(probe / 'env.txt')
    env = [l for l in lines if not l.startswith(('EDEN_TEST_BOOT=', 'EDEN_TEST_SCRIPT='))]
    assert len(env) == len(lines) - 2 and 'EDEN_UP_FAULT_LOG=1' in env
    assert (probe / 'script.txt').read_bytes() == script
    tests.append({'name': PROBE, 'title': TITLE, 'seconds': 1200, 'env': env, 'script': 'field-to-past-field.txt'})
(HERE / 'field-to-past-field.txt').write_bytes(script)
out = HERE / (f'c-{first:02d}.json' if first == last else f'c-{first:02d}-{last:02d}.json')
out.write_text(json.dumps(tests, indent=1) + '\n')
print(out.name, ':', ', '.join(t['name'] for t in tests), f'({len(tests[0]["env"])} env lines in the first, route {SHA})')
