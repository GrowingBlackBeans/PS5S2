"""Freeze 9CF's rules, make its 36 folders and its two runner plans, 8 Dec 2026 (as batch-9c/freeze.py).

    python3 -I freeze.py PKG          checks only: prints what --go would do and why it would refuse
    python3 -I freeze.py PKG --go     on the user's OK: freeze, make, plan; stops at the first fault

--go:
  1. writes BATCH-9CF-RULES.md from the draft, the DRAFT sentence becoming a FROZEN line with the time; read-only;
  2. batch_kit.py make PKG 9CF PKG: the 36 folders, each declared "base PS5, docked, 1x", checked;
  3. make-plan.py: 9cf-01.json (start 1 alone: its docked boot is checked before the rest) and 9cf-02-36.json;
  4. 9CF-frozen.json here: the rules' sha1 and the plans' sha1s, with the time.
Nothing is posted and nothing is sent to the Pi.
"""
import datetime, hashlib, json, os, pathlib, stat, subprocess, sys

P = pathlib.Path(sys.argv[1]).expanduser().resolve(); GO = '--go' in sys.argv[2:]
K = P / 'sessions/2026-11-22/findings/phase4'
HERE = pathlib.Path(__file__).resolve().parent
DRAFT, RULES = K / 'BATCH-9CF-RULES.draft.md', K / 'BATCH-9CF-RULES.md'
sys.path.insert(0, str(K))
import batch_kit  # noqa: E402
sha = lambda f: hashlib.sha1(f.read_bytes()).hexdigest()[:12]
B = '9CF'
OLD_T = '(DRAFT, 8 Dec 2026)'
OLD_P = "DRAFT, not frozen. It's frozen on the user's OK, before any folder or start, and its hash then goes in every header."
OLD_K = "## Before it's frozen (kit and runner, not yet done)"
ORDER = '`j h C v e C p t C t p C e v C h j C | C j h C v e C p t C t p C e v C h j`'
bad = []
t = DRAFT.read_text()
if RULES.exists(): bad.append(f'{RULES.name} exists already (sha1 {sha(RULES)})')
for s in (OLD_T, OLD_P, OLD_K, ORDER):
    if t.count(s) != 1: bad.append(f'the draft does not hold this once: {s[:50]}')
made = [r for *_, r in batch_kit.plan(B) if (P / r).exists()]
if made: bad.append(f'{len(made)} of 9CF\'s folders exist already ({made[0]} ...)')
if batch_kit.ORDERS[B] != [x for x in ORDER.strip('`').split() if x != '|']: bad.append('the kit\'s order is not the rules\'')
for a, (nm, ls, _) in batch_kit.BATCH[B].items():
    for n in ls:
        short = n.replace('EDEN_', '', 1)
        if f'`{short}`' not in t and f'`{n}`' not in t and f'`_{short.split("_")[-1]}`' not in t: bad.append(f'{a}: {n} not named in the rules')
print(f'9CF: {", ".join(f"{a} {x[0]} ({len(x[1])})" for a, x in batch_kit.BATCH[B].items())}; '
      f'{batch_kit.sizes(B)[1]} docked controls; order {" ".join(batch_kit.ORDERS[B])}; MINC {batch_kit.MINC[B]}, arm minimum {batch_kit.MINA[B]}; console {batch_kit.CONSOLE[B]}')
if bad: sys.exit('REFUSED:\n  ' + '\n  '.join(bad))
if not GO: sys.exit('all checks pass; --go freezes, makes and plans (on the user\'s OK)')

now = datetime.datetime.now(datetime.timezone.utc)
frozen = (f'FROZEN: {now:%Y-%m-%d %H:%M} UTC ({now.day} {now:%b}), on the user\'s OK, before any folder or start. Don\'t edit: the '
          f'hash is in every header. The draft before is `BATCH-9CF-RULES.draft.md`.')
RULES.write_text(t.replace(OLD_T, '(8 Dec 2026)', 1).replace(OLD_P, frozen, 1).replace(OLD_K, '## Kit and runner (made at the freeze)', 1))
os.chmod(RULES, stat.S_IRUSR | stat.S_IRGRP | stat.S_IROTH)
print(f'1. frozen: {RULES.name}, sha1 {sha(RULES)}, read-only')
subprocess.run([sys.executable, '-I', str(K / 'batch_kit.py'), 'make', str(P), B, str(P)], check=True)
print('2. folders made and checked')
for a in (['1'], ['2', '36']):
    subprocess.run([sys.executable, '-I', str(HERE / 'make-plan.py'), str(P), *a], check=True)
plans = ['9cf-01.json', '9cf-02-36.json']
rec = dict(batch=B, time=f'{now:%Y-%m-%d %H:%M} UTC', rules_sha1=sha(RULES), **{p: sha(HERE / p) for p in plans}, console=batch_kit.CONSOLE[B])
(HERE / '9CF-frozen.json').write_text(json.dumps(rec, indent=1) + '\n')
print(f'3. plans {", ".join(plans)}; 9CF-frozen.json written. Next: start 1 alone, its docked boot checked, then 2-36.')
