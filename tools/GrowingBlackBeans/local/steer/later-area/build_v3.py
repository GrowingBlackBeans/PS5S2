#!/usr/bin/env python3
"""Build later-area-descent.v3.txt: the field route's checked menus, the mountain map check, the user's
recorded walk (runLR2) replayed from the map check up to the foot of the second net, then a STEER read
from runLR2's capture down to the exit, a push, the village check, a stand.

    build_v3.py RECORDED_INPUT V1_SCRIPT OUT

Clocks (runLR2): the app clock is the video's + 51.1 s (the Load press, app 56.425 = video ~5.2; the first
stick, app 123.409 = video ~72.3). The mountain map first scores 100 at video 57.25 -> app 108.4: the
replay's zero. The handover is video 138.0 -> app 189.1 -> 80.7 s after the map check: Link is on the
ground below the second net, marker ~948,830, read 100% from video 110 s on."""
import sys
T0, T_HAND = 108.4, 189.1
rec, v1, out = sys.argv[1:4]
v1l = open(v1).read().split('\n')
menus = v1l[v1l.index(next(l for l in v1l if l.startswith('# --- Title'))):]
menus = menus[:menus.index(next(l for l in menus if l.startswith('# --- Loading the mountain')))]
tail = v1l[v1l.index(next(l for l in v1l if l.startswith('# --- Into the exit'))):]
ev = []
for raw in open(rec):
    w = raw.split('#')[0].split()
    if len(w) < 3: continue
    t = float(w[0])
    if t < T0 or t >= T_HAND: continue
    hold = int(w[-1]); end = t + hold / 1000
    if end > T_HAND: hold = max(1, int((T_HAND - t) * 1000))
    ev.append((t - T0, w[1:-1], hold))
ev.sort(key=lambda e: e[0])
steer = ('948,840 948,851 948,864 945,874 940,880 936,881 929,880 922,876 917,868 915,859 915,848 916,837 '
         '917,826 915,816 910,824 907,834 905,844 902,855 900,866 898,876 899,888 900,899 903,906 906,916 '
         '913,920 919,920 926,922 928,934')
head = f"""# Later-area route v3 (GrowingBlackBeans, 18 Nov 2026), built by build_v3.py: the walk down the mountain from the
# fence to the exit, the load into the village below, then a stand there. For the alpha control (T186).
#
# v1 (runLA2) met every check, then its STEER never saw the player: the harness looks for the marker only in
# x 742-992, y 743-993 per mille (minimap_steer.h), and on the top half of this map it is above that box. v2 (a save
# below the passage) was dropped: it cut the route in half. v3 REPLAYS the user's own recorded walk (runLR2,
# {len(ev)} input lines, open loop) for the top half, from 15 s after the map check through the second net, and
# STEERs the rest (read 100% in runLR2's capture from video 110 s on).
#
# Save: the user's fence save (save-exports/later-area/, made 18 Nov on the alpha), the NEWEST entry.
# Always run with EDEN_TEST_DISCARD_SAVE=1. Clock: as in v1; the replay counts from the map check.
# The replay is blind: a start where it drifts shows as a steer_timeout and does not count.
"""
body = []
body += menus
body.append('# --- Loading the mountain. Met = the mountain minimap (see v1). The replay below counts from here.')
body.append(next(l for l in v1l if l.startswith('0 WAIT 240 LOOK 892 769')))
body.append(f'# --- The replay: runLR2 app {T0}-{T_HAND} s, shifted by -{T0} s; holds cut at the handover. The user stood ~15 s first.')
for t, w, h in ev: body.append(f'{t:.3f} {" ".join(w)} {h}')
body.append(f'# --- The handover, {T_HAND - T0:.1f} s after the map check: STEER from the foot of the second net to the exit.')
body.append(f'# Points: steer-route.py on runLR2 video 135-180 s (step 6); the same line as runLA1\'s below the switchback.')
body.append(f'{T_HAND - T0:.1f} STEER 150 {steer} r=6')
body += tail
open(out, 'w').write(head + '\n'.join(body))
print(len(ev), 'replayed lines')
