"""Freeze L5S's rules (once, before sitting 1), then make one sitting's folders and its plan, 7 Dec 2026.

    python3 -I freeze.py PKG SITTING          checks only: prints what --go would do and why it would refuse
    python3 -I freeze.py PKG SITTING --go     on the user's OK: (freeze,) make, plan; stops at the first fault
    python3 -I freeze.py PKG L5S2 --amendment 1 [--go]   the same with amendment 1 (9 Dec): sitting 2 takes m3, m4 and
        m5 (36 starts) and later sittings regroup into pairs; --go first writes BATCH-L5S-AMENDMENT-1.md from its draft,
        read-only, then makes and plans. Without the flag sitting 2 is the pair m3, m4, as frozen.
    python3 -I freeze.py PKG L5S3 --amendment 2 [--go]   amendment 2 (10 Dec, on top of 1): sitting 3 takes m6, r1, r2 and
        sitting 4 r3, r4, r5 (36 starts each, sitting 2's order); --go first writes BATCH-L5S-AMENDMENT-2.md the same way.

Before --go: proof.py --write has put the sitting's singles' boots in L5S-STORES.json; s's boot is L5-STORES.json's.
--go then:
  1. only if BATCH-L5S-RULES.md doesn't exist yet: writes it from the draft, the DRAFT paragraph becoming a FROZEN
     line with the time; read-only. Later sittings use the frozen file as it is;
  2. batch_kit.py make PKG SITTING PKG: the sitting's folders (32, or 28 for L5S6), checked;
  3. make-plan.py PKG SITTING 1 N: l5s<n>-01-N.json here;
  4. <sitting>-frozen.json here: the rules' sha1, L5S-STORES.json's sha1 and the plan's sha1, with the time.
Nothing is posted and nothing is sent to the Pi.
"""
import datetime, hashlib, json, os, pathlib, re, stat, subprocess, sys

P = pathlib.Path(sys.argv[1]).expanduser().resolve()
B = sys.argv[2]; GO = '--go' in sys.argv[3:]
K = P / 'sessions/2026-11-22/findings/phase4'
AN = sys.argv[sys.argv.index('--amendment') + 1] if '--amendment' in sys.argv[3:] else None
assert AN in (None, '1', '2'), '--amendment 1 or 2'
A1 = AN is not None   # an amendment is being adopted here (1 at sitting 2, 2 at sitting 3)
A1_DRAFT, A1_FILE = K / f'BATCH-L5S-AMENDMENT-{AN or 1}.draft.md', K / f'BATCH-L5S-AMENDMENT-{AN or 1}.md'
if AN:
    os.environ[f'L5S_A{AN}'] = 'draft'   # batch_kit previews the amendment's grouping (and so do the steps run below)
HERE = pathlib.Path(__file__).resolve().parent
DRAFT, RULES, STORES = K / 'BATCH-L5S-RULES.draft.md', K / 'BATCH-L5S-RULES.md', K / 'L5S-STORES.json'
sys.path.insert(0, str(K))
import batch_kit  # noqa: E402
sha = lambda f: hashlib.sha1(f.read_bytes()).hexdigest()[:12]

assert B in batch_kit.L5S_SITTINGS, f'sitting: one of {list(batch_kit.L5S_SITTINGS)}'
bad = []
boots = batch_kit.store_boots(B)
for a in batch_kit.BATCH[B]:
    b = boots.get(a)
    if not b: bad.append(f'{a}: no proved boot (proof.py --write first)'); continue
    if b.get('copy') != batch_kit.STORE_ARM[(B, a)]: bad.append(f'{a}: copy {b.get("copy")}')
    if (b.get('store_state'), b.get('left_to_prepare')) != ('reused', 0): bad.append(f'{a}: not reused with 0 left')
    if a == 's':
        if b.get('shader_store') != 'prep_5093ab9e' or (b.get('own_records'), b.get('total_pipeline_count')) == (3, 4): bad.append('s: not ws2\'s name with title-built counts')
    elif b.get('shader_store') in (None, 'prep_5093ab9e'): bad.append(f'{a}: not a store of its own')
    elif b.get('line') != batch_kit.BATCH[B][a][1][0]: bad.append(f'{a}: its boot is for {b.get("line")}')
if A1:
    at = {'1': 'L5S2', '2': 'L5S3'}[AN]
    if B != at: bad.append(f'amendment {AN} is adopted at {at} only')
    if A1_FILE.exists(): bad.append(f'{A1_FILE.name} exists already: amendment {AN} is in force, drop --amendment')
    if AN == '2' and not (K / 'BATCH-L5S-AMENDMENT-1.md').exists(): bad.append('amendment 2 sits on amendment 1, which is not frozen')
    if not A1_DRAFT.exists() or len(re.findall(r'^DRAFT, ', A1_DRAFT.read_text(), re.M)) != 1: bad.append('the amendment draft or its one DRAFT line is missing')
elif B == 'L5S2' and not A1_FILE.exists():
    print('sitting 2 as frozen: the pair m3, m4 (pass --amendment 1 for m3, m4, m5)')
made = [r for *_, r in batch_kit.plan(B) if (P / r).exists()]
if made: bad.append(f'{len(made)} of {B}\'s folders exist already ({made[0]} ...)')
head = re.compile(r'^DRAFT, 7 Dec 2026\..*?the rules here don\'t change\.\n', re.S | re.M)
if not RULES.exists():
    if len(head.findall(DRAFT.read_text())) != 1: bad.append('the draft\'s DRAFT paragraph was not found once')
    if B != 'L5S1': bad.append(f'the rules are not frozen, and {B} is not the first sitting')

print(f'{B}: ' + ', '.join(f'{a} = {batch_kit.BATCH[B][a][0]} on {batch_kit.STORE_ARM[(B, a)]}' for a in batch_kit.BATCH[B]))
print('boots: ' + ', '.join(f'{a} {b["shader_store"]} own {b["own_records"]} TPC {b["total_pipeline_count"]}' for a, b in boots.items()))
print(f'order: {"".join(batch_kit.ORDERS[B])} ({batch_kit.sizes(B)[0]} starts); rules ' + (f'frozen, sha1 {sha(RULES)}' if RULES.exists() else 'to freeze from the draft'))
if bad: sys.exit('REFUSED:\n  ' + '\n  '.join(bad))
if not GO: sys.exit('all checks pass; --go ' + ('freezes, ' if not RULES.exists() else '') + 'makes and plans (on the user\'s OK)')

now = datetime.datetime.now(datetime.timezone.utc)
if not RULES.exists():
    t = DRAFT.read_text()
    frozen = (f'FROZEN: {now:%Y-%m-%d %H:%M} UTC ({now.day} {now:%b}), on the user\'s OK, before sitting 1\'s folders or first start. '
              f'Don\'t edit: the hash is in every header. The draft before is `BATCH-L5S-RULES.draft.md`. Each sitting\'s '
              f'proved boots are in `L5S-STORES.json`; its sha1 at that sitting\'s freeze is in `automation/batch-l5s/<sitting>-frozen.json`.\n')
    RULES.write_text(head.sub(lambda m: frozen, t, count=1))
    os.chmod(RULES, stat.S_IRUSR | stat.S_IRGRP | stat.S_IROTH)
    print(f'1. frozen: {RULES.name}, sha1 {sha(RULES)}, read-only')
else:
    print(f'1. the rules were frozen already: {RULES.name}, sha1 {sha(RULES)}')
if A1:
    a = A1_DRAFT.read_text()
    A1_FILE.write_text(re.sub(r'^DRAFT, .*$', f'FROZEN: {now:%Y-%m-%d %H:%M} UTC ({now.day} {now:%b}), on the user\'s OK, before {B}\'s '
                              f'folders or first start. Don\'t edit. The draft before is `{A1_DRAFT.name}`.', a, count=1, flags=re.M))
    os.chmod(A1_FILE, stat.S_IRUSR | stat.S_IRGRP | stat.S_IROTH)
    print(f'1a. amendment {AN} frozen: {A1_FILE.name}, sha1 {sha(A1_FILE)}, read-only')
subprocess.run([sys.executable, '-I', str(K / 'batch_kit.py'), 'make', str(P), B, str(P)], check=True)
print('2. folders made and checked')
N = batch_kit.sizes(B)[0]
subprocess.run([sys.executable, '-I', str(HERE / 'make-plan.py'), str(P), B, '1', str(N)], check=True)
plan = HERE / f'{B.lower()}-01-{N:02d}.json'
rec = dict(sitting=B, time=f'{now:%Y-%m-%d %H:%M} UTC', rules_sha1=sha(RULES), stores_sha1=sha(STORES), plan=plan.name, plan_sha1=sha(plan),
           singles={a: batch_kit.BATCH[B][a][0] for a in batch_kit.BATCH[B]},
           **{f'amendment_{n}': x.name for n in '12' if (x := K / f'BATCH-L5S-AMENDMENT-{n}.md').exists()},
           **{f'amendment_{n}_sha1': sha(x) for n in '12' if (x := K / f'BATCH-L5S-AMENDMENT-{n}.md').exists()})
(HERE / f'{B}-frozen.json').write_text(json.dumps(rec, indent=1) + '\n')
print(f'3. plan {plan.name}, sha1 {rec["plan_sha1"]}; {B}-frozen.json written. Next: the plan to the Pi.')
