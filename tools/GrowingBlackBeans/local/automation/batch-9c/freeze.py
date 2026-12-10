"""Freeze 9C's rules, make its 16 folders and its two runner plans, 8 Dec 2026 (as batch-l5s/freeze.py).

    python3 -I freeze.py PKG          checks only: prints what --go would do and why it would refuse
    python3 -I freeze.py PKG --go     on the user's OK: freeze, make, plan; stops at the first fault

--go:
  1. writes BATCH-9C-RULES.md from the draft, the DRAFT sentence becoming a FROZEN line with the time; read-only;
  2. batch_kit.py make PKG 9C PKG: the 16 folders, each declared "base PS5, docked, 1x", checked;
  3. make-plan.py: 9c-01.json (start 1 alone: its docked boot is checked before the rest) and 9c-02-16.json;
  4. 9C-frozen.json here: the rules' sha1 and the plans' sha1s, with the time.
Nothing is posted and nothing is sent to the Pi.
"""
import datetime, hashlib, json, os, pathlib, stat, subprocess, sys

P = pathlib.Path(sys.argv[1]).expanduser().resolve(); GO = '--go' in sys.argv[2:]
K = P / 'sessions/2026-11-22/findings/phase4'
HERE = pathlib.Path(__file__).resolve().parent
DRAFT, RULES = K / 'BATCH-9C-RULES.draft.md', K / 'BATCH-9C-RULES.md'
sys.path.insert(0, str(K))
import batch_kit  # noqa: E402
sha = lambda f: hashlib.sha1(f.read_bytes()).hexdigest()[:12]
B = '9C'
OLD_T = '(DRAFT, 8 Dec 2026)'
OLD_P = "DRAFT: not frozen. It freezes on the user's OK, before any folder is made and before start 1."
bad = []
t = DRAFT.read_text()
if RULES.exists(): bad.append(f'{RULES.name} exists already (sha1 {sha(RULES)})')
if t.count(OLD_T) != 1 or t.count(OLD_P) != 1: bad.append('the draft\'s DRAFT title or sentence was not found once')
made = [r for *_, r in batch_kit.plan(B) if (P / r).exists()]
if made: bad.append(f'{len(made)} of 9C\'s folders exist already ({made[0]} ...)')
if batch_kit.ORDERS[B] != [x.lower() if x == 'Q' else x for x in '`C Q Q C Q C C Q Q C C Q C Q Q C`'.strip('`').split()]: bad.append('the kit\'s order is not the rules\'')
if '`C Q Q C Q C C Q Q C C Q C Q Q C`' not in t: bad.append('the rules\' order line was not found')
print(f'9C: q = {batch_kit.BATCH[B]["q"][0]} ({len(batch_kit.NINEC)} lines), against {batch_kit.sizes(B)[1]} docked controls; '
      f'order {" ".join(batch_kit.ORDERS[B])}; MINC {batch_kit.MINC[B]}, arm minimum {batch_kit.MINA[B]}; console {batch_kit.CONSOLE[B]}')
if bad: sys.exit('REFUSED:\n  ' + '\n  '.join(bad))
if not GO: sys.exit('all checks pass; --go freezes, makes and plans (on the user\'s OK)')

now = datetime.datetime.now(datetime.timezone.utc)
frozen = (f'FROZEN: {now:%Y-%m-%d %H:%M} UTC ({now.day} {now:%b}), on the user\'s OK, before any folder or start. Don\'t edit: the '
          f'hash is in every header. The draft before is `BATCH-9C-RULES.draft.md`; the arm is `q` in the kit and the folders.')
RULES.write_text(t.replace(OLD_T, '(8 Dec 2026)', 1).replace(OLD_P, frozen, 1))
os.chmod(RULES, stat.S_IRUSR | stat.S_IRGRP | stat.S_IROTH)
print(f'1. frozen: {RULES.name}, sha1 {sha(RULES)}, read-only')
subprocess.run([sys.executable, '-I', str(K / 'batch_kit.py'), 'make', str(P), B, str(P)], check=True)
print('2. folders made and checked')
for a in (['1'], ['2', '16']):
    subprocess.run([sys.executable, '-I', str(HERE / 'make-plan.py'), str(P), *a], check=True)
plans = ['9c-01.json', '9c-02-16.json']
rec = dict(batch=B, time=f'{now:%Y-%m-%d %H:%M} UTC', rules_sha1=sha(RULES), **{p: sha(HERE / p) for p in plans}, console=batch_kit.CONSOLE[B])
(HERE / '9C-frozen.json').write_text(json.dumps(rec, indent=1) + '\n')
print(f'3. plans {", ".join(plans)}; 9C-frozen.json written. Next: start 1 alone, its docked boot checked, then 2-16.')
