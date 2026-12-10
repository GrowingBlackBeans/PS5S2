"""Freeze batch L5's rules, make its 32 folders and write night 2's plan (BATCH-L5-RULES.draft.md, RUN.md), 6 Dec 2026.

    python3 -I freeze.py PKG          checks only: prints what --go would do and why it would refuse
    python3 -I freeze.py PKG --go     on the user's OK: freeze, make, plan (stops at the first fault)

Before --go: proof.py has written all three boots (m, r and s, amendment 2) into L5-STORES.json, and the draft's
"The proved boots" lists s's boot instead of "to be proved". --go then:
  1. writes BATCH-L5-RULES.md from the draft: the DRAFT paragraph becomes a FROZEN line with the time and
     L5-STORES.json's sha1; read-only. Prints its sha1 (it goes in every folder's header, and on D2);
  2. batch_kit.py make PKG L5 PKG: the 32 folders, checked;
  3. make-plan.py PKG 1 32: l5-01-32.json beside this file.
Nothing is posted and nothing is sent to the Pi.
"""
import datetime, hashlib, json, os, pathlib, re, stat, subprocess, sys

P = pathlib.Path(sys.argv[1]).expanduser().resolve()
GO = '--go' in sys.argv[2:]
K = P / 'sessions/2026-11-22/findings/phase4'
HERE = pathlib.Path(__file__).resolve().parent
DRAFT, RULES, STORES = K / 'BATCH-L5-RULES.draft.md', K / 'BATCH-L5-RULES.md', K / 'L5-STORES.json'
sys.path.insert(0, str(K))
import batch_kit  # noqa: E402

bad = []
boots = json.loads(STORES.read_text()) if STORES.exists() else {}
for a in batch_kit.L5:
    b = boots.get(a)
    if not b: bad.append(f'{a}: no proved boot in {STORES.name} (proof.py --write [--add] first)'); continue
    if b.get('copy') != batch_kit.STORE_ARM[('L5', a)]: bad.append(f'{a}: copy {b.get("copy")}')
    if (b.get('store_state'), b.get('left_to_prepare')) != ('reused', 0): bad.append(f'{a}: not reused with 0 left')
    if ('L5', a) in batch_kit.STORE_CONTROL:
        if b.get('shader_store') != 'prep_5093ab9e' or (b.get('own_records'), b.get('total_pipeline_count')) == (3, 4):
            bad.append(f'{a}: not ws2\'s name with title-built counts')
    elif b.get('shader_store') in (None, 'prep_5093ab9e'): bad.append(f'{a}: not a store of its own')
t = DRAFT.read_text()
if 'to be proved' in t: bad.append('the draft still says s is "to be proved": write its boot into "The proved boots" first')
for a, b in boots.items():
    if b.get('shader_store') and b['shader_store'] not in t: bad.append(f'{a}: its store {b["shader_store"]} is not in the draft')
if RULES.exists(): bad.append(f'{RULES.name} exists: frozen already')
made = [r for *_, r in batch_kit.plan('L5') if (P / r).exists()]
if made: bad.append(f'{len(made)} batch folders exist already ({made[0]} ...)')
head = re.compile(r'^DRAFT, 5 Dec 2026.*?its sha1 then goes in every header\. ', re.S | re.M)
if len(head.findall(t)) != 1: bad.append('the draft\'s DRAFT paragraph was not found once')
if not t.startswith('# ') or '(DRAFT)' not in t.split('\n', 1)[0]: bad.append('the draft\'s title has no (DRAFT)')

print(f'stores: ' + ', '.join(f'{a} {b["shader_store"]} own {b["own_records"]} TPC {b["total_pipeline_count"]}' for a, b in boots.items()))
print(f'order: {"".join(batch_kit.ORDERS["L5"])} ({batch_kit.sizes("L5")[0]} starts)')
if bad: sys.exit('REFUSED:\n  ' + '\n  '.join(bad))
if not GO: sys.exit('all checks pass; --go freezes, makes and plans (on the user\'s OK)')

ssha = hashlib.sha1(STORES.read_bytes()).hexdigest()[:12]
now = datetime.datetime.now(datetime.timezone.utc)
frozen = (f'FROZEN: {now:%Y-%m-%d %H:%M} UTC ({now.day} {now:%b}), on the user\'s OK, after all three stores were proved '
          f'(`L5-STORES.json` sha1 {ssha}) and before any folder was made or start 1. Don\'t edit: the hash is in every header. '
          f'The draft before is `BATCH-L5-RULES.draft.md`. ')
out = head.sub(frozen, t, count=1)
lines = out.split('\n'); lines[0] = lines[0].replace(' (DRAFT)', ''); out = '\n'.join(lines)
RULES.write_text(out)
os.chmod(RULES, stat.S_IRUSR | stat.S_IRGRP | stat.S_IROTH)
rsha = hashlib.sha1(RULES.read_bytes()).hexdigest()[:12]
print(f'1. frozen: {RULES.name}, sha1 {rsha}, read-only')
subprocess.run([sys.executable, '-I', str(K / 'batch_kit.py'), 'make', str(P), 'L5', str(P)], check=True)
print('2. folders made and checked')
subprocess.run([sys.executable, '-I', str(HERE / 'make-plan.py'), str(P), '1', '32'], check=True)
psha = hashlib.sha1((HERE / 'l5-01-32.json').read_bytes()).hexdigest()[:12]
print(f'3. plan l5-01-32.json, sha1 {psha}. Next: the D2 post (on the user\'s OK), then the plan to the Pi.')
