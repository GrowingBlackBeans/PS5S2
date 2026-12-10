"""DG amendment 3, point 4: the sitting check over three sittings (4 Dec 2026). python3 -I sitting_check_dg.py <PKG>
Sitting 1 = starts 1-2 (3 Dec), sitting 2 = starts 4-16 and 3 (3-4 Dec night), sitting 3 = starts 17-19 (4 Dec).
Eligible controls only, the six numbers, two-sided exact permutation (sitting_check.py's test, same reader).
Comparisons: 3 against 1+2 pooled (the new sitting), 2 against 3, 1 against 2. Any p < 0.01: the sittings differ
and the arm is hold. A comparison whose smallest possible p is >= 0.01 is printed but can't flag, and says so."""
import sys, pathlib, itertools, statistics, io, contextlib, re
from math import comb
P = pathlib.Path(sys.argv[1]); K = P / 'sessions/2026-11-22/findings/phase4'
sys.path.insert(0, str(K)); import batch_kit as bk
STK = str(pathlib.Path.home() / 'Desktop/work/gbb-tools/stk')
SITTING = {1: {1, 2}, 2: set(range(3, 17)), 3: {17, 18, 19}}


def nums(n):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf): bk.start(P, 'DG', P, n, STK)
    t = buf.getvalue()
    return 'eligible control True' in t, (eval(re.search(r'(\{.*\})', t).group(1)) if '{' in t else None)


def perm_p(a, b):
    obs = abs(statistics.mean(a) - statistics.mean(b)); x = a + b; hits = tot = 0
    for c in itertools.combinations(range(len(x)), len(a)):
        s = set(c); A = [x[i] for i in s]; B = [x[i] for i in range(len(x)) if i not in s]
        tot += 1; hits += abs(statistics.mean(A) - statistics.mean(B)) >= obs - 1e-12
    return hits / tot


side = {1: [], 2: [], 3: []}
for n, kind, _i, run in bk.plan('DG'):
    if kind != 'C': continue
    el, d = nums(n)
    if not el: print(f'{run}: not eligible'); continue
    side[next(s for s, ns in SITTING.items() if n in ns)].append((run, d))
for s in side: print(f'sitting {s}:', [r for r, _ in side[s]])
worst = 1
for name, a_s, b_s in (('3 vs 1+2', side[3], side[1] + side[2]), ('2 vs 3', side[2], side[3]), ('1 vs 2', side[1], side[2])):
    floor = 2 / comb(len(a_s) + len(b_s), len(a_s))
    can = floor < 0.01
    print(f'\n{name}  ({len(a_s)} against {len(b_s)}; smallest possible p {floor:.4f}{"" if can else ": CAN NOT FLAG"})')
    for k, w in bk.NUMS.items():
        a = [d[k] for _, d in a_s if d.get(k) is not None]; b = [d[k] for _, d in b_s if d.get(k) is not None]
        p = perm_p(a, b)
        if can: worst = min(worst, p)
        print(f'  {w:28} median {statistics.median(a):>9}  against {statistics.median(b):>9}  p {p:.3f}')
print('\nSITTINGS DIFFER: the arm is hold' if worst < 0.01 else '\nsittings alike (no p < 0.01 where one can show): the pooled read stands')
