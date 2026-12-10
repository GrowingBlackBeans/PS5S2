"""Lane 4's singles call: what each L4S arm did alone, set against what its groups did in the two mixes (1 Dec 2026).

    python3 -I automation/batch-l4s/singles.py PKG STK [RUNS]        RUNS: where the runM1L4S folders are (default PKG)
    python3 -I automation/batch-l4s/singles.py --test                 the crediting rule on made-up cases

BATCH-L4S-RULES.md, "The calls":
- moved alone (after moving in both mixes): the unit carries that move; its size is arm median against control median;
- quiet alone: "removed, no harm seen alone", and its mix moves are credited to partners that moved alone;
- a group move that no partner carries alone is "unexplained", and that's a question for the next batch.
The mix moves below are PR #54's read (docs/GrowingBlackBeans/batch-l4-read-2026-11-30.md), typed from its table.
A partner that is not in L4S is named as untested alone, so an unexplained group shows what is still out there:
SHADER_REMOVAL_REFRESH runs alone in the next batch, and units that moved in one mix were explained by the rules.
"""
import pathlib, statistics as st, sys

BATCH = 'L4S'   # the smoke test sets 'L4B' (1 Dec): same arm letters, so the reading path runs on real data
UNIT = {'a': 'PS5_PIN/PS5_PLACE', 'b': 'UP_OOT_POLL_BACKOFF', 'd': 'JIT_DISPATCH_BITS', 'e': 'UP_TC_SHORT_COLLECT',
        'f': 'UP_TC_OOM_SPARE_FRAMES', 'g': 'MESA_SHADER_CACHE_MAX_SIZE', 'j': 'RADV_PS5_DISK_CACHE_PUT_NEW',
        'k': 'UP_STALE_TARGETS'}
# each mix group that moved: its numbers that moved (the kit's keys), and its members (L4S arm letter, or a name)
MIX = {('L4', 'q'): (['refusals', 'black', 'worst'], ['PIPELINE_MEMORY_GATE_*', 'g', 'k', 'b']),
       ('L4', 'r'): (['walk'], ['UP_SHADER_REMOVAL_REFRESH', 'RADV_PS5_DISK_CACHE_SKIP_KNOWN', 'e', 'a']),
       ('L4', 's'): (['refusals', 'black', 'u16', 'load'], ['UP_KEEP_BOOT_PIPELINES/_FLOOR_MIB', 'j', 'f', 'd']),
       ('L4B', 'b'): (['walk'], ['a', 'UP_PREP_UNREAD_HANDLE', 'RADV_PS5_DISK_CACHE_DRAIN_EXIT', 'b']),
       ('L4B', 'd'): (['black'], ['d', 'UP_FIRST_START_LIST_WRITE', 'UP_DRIVER_CACHE_EVERY', 'e']),
       ('L4B', 'e'): (['black'], ['f', 'UP_IR_FREE_RUNTIME', 'g', 'UP_FRITCHII_WIDEAFF']),
       ('L4B', 'g'): (['black', 'load'], ['UP_SHADER_REMOVAL_REFRESH', 'j', 'k'])}
LABEL = {'refusals': 'refusals', 'black': 'at the black', 'u16': 's under 16 MiB', 'worst': 'worst after the black',
         'load': 'load', 'walk': 'field walk'}


def credit(alone):
    """alone: arm letter -> set of numbers it moved on alone ('crash' for harm). Returns one line per mix group."""
    out = []
    for (mix, grp), (nums, members) in MIX.items():
        tested = [m for m in members if m in UNIT]; untested = [m for m in members if m not in UNIT]
        parts = []
        for k in nums:
            who = [UNIT[m] for m in tested if k in alone.get(m, ()) or 'crash' in alone.get(m, ())]
            parts.append(f"{LABEL[k]}: {', '.join(who) if who else 'UNEXPLAINED by the singles'}")
        line = f"{mix} {grp}: " + '; '.join(parts)
        if untested and any('UNEXPLAINED' in p for p in parts):
            line += f"  (not run alone: {', '.join(untested)})"
        out.append(line)
    return out


def test():
    assert credit({})[0].startswith('L4 q: refusals: UNEXPLAINED')
    c = credit({'a': {'walk'}, 'k': {'black'}})
    assert c[1] == 'L4 r: field walk: PS5_PIN/PS5_PLACE' and c[3] == 'L4B b: field walk: PS5_PIN/PS5_PLACE', c
    assert 'at the black: UP_STALE_TARGETS' in c[0] and 'refusals: UNEXPLAINED' in c[0] and 'not run alone' in c[0], c[0]
    assert c[6].startswith('L4B g: at the black: UP_STALE_TARGETS; load: UNEXPLAINED') and 'UP_SHADER_REMOVAL_REFRESH' in c[6]
    assert 'refusals: UP_TC_OOM_SPARE_FRAMES' in credit({'f': {'crash'}})[2]
    print('credit: 5 cases ok')


def main(P, stk, O):
    sys.path.insert(0, str(P / 'sessions/2026-11-22/findings/phase4')); import batch_kit as K
    got = [(a, r, K.row(P, O / r, stk)) for i, a, n, r in K.plan(BATCH) if (O / r / 'stderr.log').exists()]
    if len(got) < K.sizes(BATCH)[0]: raise SystemExit(f'{len(got)} of 44 back: the rules read all 44 together')
    for a, r, x in got:
        if a == 'C' and x['cut_late']: x['eligible'] = True
        if K.env_ran(BATCH, a, x): x['warm'] = x['eligible'] = False
    C = [x for a, _, x in got if a == 'C' and x['eligible'] and x['ok']]
    ccr = sum(x['crashed'] for a, _, x in got if a == 'C' and x['warm'])
    if len(C) < K.MINC[BATCH]: raise SystemExit(f'HOLD: {len(C)} eligible controls')
    alone = {}
    print(f'L4S alone ({len(C)} eligible controls; moved at p < {K.P_MOVE}):')
    for a in UNIT:
        X = [x for k, _, x in got if k == a and x['warm']]; live = [x for x in X if x['ok']]
        crashed = sum(x['crashed'] for x in X)
        if crashed and not ccr: alone[a] = {'crash'}; print(f'  {a} {UNIT[a]}: MOVED, {crashed} crashed'); continue
        if len(live) < 4: print(f'  {a} {UNIT[a]}: HOLD, {len(live)} of 4'); continue
        R = K.compare(live, C); mv = {k for k, v in R.items() if v and v[4] < K.P_MOVE}; alone[a] = mv
        size = '; '.join(f"{LABEL[k]} {st.median([x[k] for x in live]):g} v {st.median([x[k] for x in C]):g} (p {R[k][4]:.4f})"
                         for k in K.NUMS if k in mv)
        print(f"  {a} {UNIT[a]}: " + (f'moved alone: {size}' if mv else 'quiet: removed, no harm seen alone'))
    print('\nThe mixes, credited:')
    for l in credit(alone): print('  ' + l)
    print('\nA unit that moved alone on a number its groups did not move on is named in the read, not credited here.')


if __name__ == '__main__':
    if sys.argv[1:] == ['--test']: test()
    else:
        P = pathlib.Path(sys.argv[1]).expanduser()
        main(P, sys.argv[2], pathlib.Path(sys.argv[3]).expanduser() if len(sys.argv) > 3 else P)
