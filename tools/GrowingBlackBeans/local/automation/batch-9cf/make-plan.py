"""Batch 9CF's starts as a runner plan (as batch-l5s/make-plan.py, every start on ws2), 8 Dec 2026.

    python3 -I make-plan.py PKG FIRST [LAST]     writes 9cf-FIRST[-LAST].json here

Each test is one batch folder: its env.txt's settings lines without EDEN_TEST_BOOT and EDEN_TEST_SCRIPT, the route.
Every start restores ws2 (--warm-copy). Docked is the app's menu, set by hand; nothing in the env says docked.
Reads only; touches nothing outside this folder.
"""
import hashlib, json, pathlib, sys

P = pathlib.Path(sys.argv[1]).expanduser()
sys.path.insert(0, str(P / 'sessions/2026-11-22/findings/phase4'))
import batch_kit  # noqa: E402

B = '9CF'
first = int(sys.argv[2]); last = int(sys.argv[3]) if len(sys.argv) > 3 else first
HERE = pathlib.Path(__file__).resolve().parent
TITLE, SHA = '0400486024DEC000', 'c4fada64155f'
tests, script = [], None
batch_kit.rules(B)   # the frozen rules must exist
for i, a, n, r in batch_kit.plan(B)[first - 1:last]:
    d = P / r
    lines = batch_kit.settings(d / 'env.txt')
    assert f'EDEN_TEST_BOOT={TITLE}' in lines, f'{r}: no EDEN_TEST_BOOT={TITLE}'
    env = [l for l in lines if not l.startswith(('EDEN_TEST_BOOT=', 'EDEN_TEST_SCRIPT='))]
    assert len(env) == len(lines) - 2, f'{r}: not exactly one EDEN_TEST_BOOT and one EDEN_TEST_SCRIPT'
    assert json.loads((d / 'declared.json').read_text())['console'] == batch_kit.CONSOLE[B], f'{r}: not declared docked'
    s = (d / 'script.txt').read_bytes()
    assert hashlib.sha1(s).hexdigest()[:12] == SHA, f'{r}: script is not {SHA}'
    assert script in (None, s)
    script = s
    tests.append({'name': r, 'title': TITLE, 'seconds': 1200, 'env': env, 'script': 'field-to-past-field.txt', 'fast_check': True})
(HERE / 'field-to-past-field.txt').write_bytes(script)
out = HERE / (f'9cf-{first:02d}.json' if first == last else f'9cf-{first:02d}-{last:02d}.json')
out.write_text(json.dumps(tests, indent=1) + '\n')
print(out.name, ':', len(tests), 'tests,', ', '.join(t['name'] for t in tests[:3]), '...', f'({len(tests[0]["env"])} env lines in the first, route {SHA})')
