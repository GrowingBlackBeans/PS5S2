"""Batch L5 start(s) as a runner plan (Vampinity's runner, PR 38 at 31ace18, with warm_copy of 3 Dec).

    python3 -I make-plan.py PKG FIRST [LAST]     writes l5-FIRST[-LAST].json and field-to-past-field.txt here

Each test is one batch folder (runM1L5-NN-...): its env.txt's settings lines, in order, without EDEN_TEST_BOOT and
EDEN_TEST_SCRIPT (the runner writes those itself; the title stays the same), its script.txt as the route. Nothing
else changes, but an arm start restores its own store
(warm_copy: l5-m, l5-r or l5-s, beside --warm-copy's ws2), and only once L5-STORES.json holds that arm's proved boot. The test's name is the folder's name, so the runner's folder is run<k>-<that name>.
Reads only; touches nothing outside this folder.
"""
import hashlib, json, pathlib, sys

P = pathlib.Path(sys.argv[1]).expanduser()
sys.path.insert(0, str(P / 'sessions/2026-11-22/findings/phase4'))
import batch_kit  # noqa: E402  the batch's own order, names and settings reader

first = int(sys.argv[2]); last = int(sys.argv[3]) if len(sys.argv) > 3 else first
HERE = pathlib.Path(__file__).resolve().parent
TITLE, SHA = '0400486024DEC000', 'c4fada64155f'
tests, script = [], None
boots = batch_kit.store_boots('L5')
batch_kit.rules('L5')   # the frozen rules must exist
for i, a, n, r in batch_kit.plan('L5')[first - 1:last]:
    d = P / r
    lines = batch_kit.settings(d / 'env.txt')
    assert f'EDEN_TEST_BOOT={TITLE}' in lines, f'{r}: no EDEN_TEST_BOOT={TITLE}'
    env = [l for l in lines if not l.startswith(('EDEN_TEST_BOOT=', 'EDEN_TEST_SCRIPT='))]
    assert len(env) == len(lines) - 2, f'{r}: not exactly one EDEN_TEST_BOOT and one EDEN_TEST_SCRIPT'
    s = (d / 'script.txt').read_bytes()
    assert hashlib.sha1(s).hexdigest()[:12] == SHA, f'{r}: script is not {SHA}'
    assert script in (None, s)
    script = s
    t = {'name': r, 'title': TITLE, 'seconds': 1200, 'env': env, 'script': 'field-to-past-field.txt', 'fast_check': True}
    if a != 'C':
        assert a in boots, f'{r}: no proved boot for arm {a} in L5-STORES.json (proof.py --write first)'
        t['warm_copy'] = batch_kit.STORE_ARM[('L5', a)]
        assert boots[a]['copy'] == t['warm_copy'] and t['warm_copy'] in (d / 'env.txt').read_text(), f'{r}: store copy'
    tests.append(t)
(HERE / 'field-to-past-field.txt').write_bytes(script)
out = HERE / (f'l5-{first:02d}.json' if first == last else f'l5-{first:02d}-{last:02d}.json')
out.write_text(json.dumps(tests, indent=1) + '\n')
print(out.name, ':', ', '.join(t['name'] for t in tests), f'({len(tests[0]["env"])} env lines in the first, route {SHA})')
