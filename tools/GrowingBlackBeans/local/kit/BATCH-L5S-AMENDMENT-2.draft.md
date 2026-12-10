# Batch L5S, amendment 2: three singles a sitting for the rest, four sittings in all (written 2026-12-10, before sitting 3)

DRAFT, 10 Dec 2026. Not in force until `freeze.py PKG L5S3 --amendment 2 --go` writes `BATCH-L5S-AMENDMENT-2.md` from it, on the user's OK, before any of sitting 3's folders or starts.

It sits on the rules (`BATCH-L5S-RULES.md`, sha1 a27ba0d045be) and amendment 1 (`BATCH-L5S-AMENDMENT-1.md`, sha1 f89b53c13b86). Amendment 1 put three singles in sitting 2 and left the rest as three pairs: m6+r1, r2+r3, r4+r5. Sitting 2 ran three singles cleanly (36 of 36, 419 min, 16 of 16 controls eligible; `read-L5S2.txt`). On 10 Dec the user asked to finish the remaining work as fast as the console allows, with the console free from 05:00 to 07:00 every morning for play. Each sitting's fixed part (16 controls and 8 s, about 4 h 40) costs the same for two singles or three. Three a sitting finishes L5S in two sittings instead of three.

What changes:
1. **The grouping.** Sitting 1: m1, m2 (as run). Sitting 2: m3, m4, m5 (as run). **Sitting 3: m6, r1, r2. Sitting 4: r3, r4, r5.** There is no sitting 5. In the kit the singles are a, b and d in that order (sitting 3: a m6, b r1, d r2; sitting 4: a r3, b r4, d r5).
2. **The order of sittings 3 and 4** is sitting 2's 36-start order, unchanged:

   `C s C a C b C d s C s C b a C d s C | C s d C a b C s C s d C b C a C s C`

   Every unit sits at mean place 18.5 (the kit checks it). About 7.0 h (sitting 2 took 419 min).
3. **The builds.** Each sitting's three stores are built the same day, in one plan, before it runs (`build-m6-r1-r2.json`, then `build-r3-r4-r5.json`). Each is built and proved as "The stores" says: set start 1 from rs1, set start 2, a proof start on the field route. Three stores take about 13 h 20 (m3/m4: 531 min for two; m5: 267 min alone).
4. **The Pi's room.** A three-store build saves six copies (~2.0 GiB each), and the runner keeps 5 GiB free, so about 18 GB must be free before the build. The section "Before the next pair's builds" applies to each sitting's three copies: a sitting's copies are deleted only after it is read.
5. **If a store isn't proved by the sitting's freeze,** that sitting runs the other two singles in the rules' 32-start pair order, and the third goes to the next sitting (or a sitting of its own in the rules' 28-start order).

Unchanged:
- every single (the control minus one line, on its own title-built store);
- s on `l5-s`, the controls on ws2, the console (handheld, 1x) and the route;
- what counts, MINC 13 and MINS 6;
- the seven numbers;
- each single called against its own sitting's s at p < 0.01 on any of the seven, with the controls reported beside it;
- the Moved, Quiet, Hold and Stop calls, and what follows all the sittings.

The chance section holds: each single is still one 4-v-8 test against s, so the false-move figure per single and over all eleven is the same. Three singles share one sitting's s, as in sitting 2; the calls are not pooled.

If a sitting stops part-way, the rest of it runs in order and reruns at the end, as the rules say. A night lost moves the sitting after it by a day.
