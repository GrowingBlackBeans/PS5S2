"""An L5S sitting's starts as a runner plan (as automation/batch-l5/make-plan.py, for one sitting), 7 Dec 2026.

    python3 -I make-plan.py PKG SITTING FIRST [LAST]     SITTING: L5S1 ... L5S6; writes l5s<n>-FIRST[-LAST].json here

Each test is one batch folder: its env.txt's settings lines without EDEN_TEST_BOOT and EDEN_TEST_SCRIPT, the route.
A single's start restores its own store (l5s-<key>), an s start l5-s, a control ws2 (--warm-copy), and only once the
store's proved boot is in L5S-STORES.json (or L5-STORES.json for s). Reads only; touches nothing outside this folder.
"""
import hashlib, json, pathlib, sys

P = pathlib.Path(sys.argv[1]).expanduser()
sys.path.insert(0, str(P / 'sessions/2026-11-22/findings/phase4'))
import batch_kit  # noqa: E402

B = sys.argv[2]; assert B in batch_kit.L5S_SITTINGS, f'sitting: one of {list(batch_kit.L5S_SITTINGS)}'
first = int(sys.argv[3]); last = int(sys.argv[4]) if len(sys.argv) > 4 else first
HERE = pathlib.Path(__file__).resolve().parent
TITLE, SHA = '0400486024DEC000', 'c4fada64155f'
tests, script = [], None
boots = batch_kit.store_boots(B)
batch_kit.rules(B)   # the frozen rules must exist
for i, a, n, r in batch_kit.plan(B)[first - 1:last]:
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
        assert a in boots, f'{r}: no proved boot for arm {a} (proof.py --write first)'
        t['warm_copy'] = batch_kit.STORE_ARM[(B, a)]
        assert boots[a]['copy'] == t['warm_copy'] and t['warm_copy'] in (d / 'env.txt').read_text(), f'{r}: store copy'
    tests.append(t)
(HERE / 'field-to-past-field.txt').write_bytes(script)
tag = B.lower()
out = HERE / (f'{tag}-{first:02d}.json' if first == last else f'{tag}-{first:02d}-{last:02d}.json')
out.write_text(json.dumps(tests, indent=1) + '\n')
print(out.name, ':', len(tests), 'tests,', ', '.join(t['name'] for t in tests[:3]), '...', f'({len(tests[0]["env"])} env lines in the first, route {SHA})')
