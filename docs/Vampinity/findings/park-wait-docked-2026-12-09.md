# Park wait, docked: about +2.4 fps on the field walk over three sittings, with two costs to know

> **Base: OFF the control's base (MEASURING.md §1a).** Every start ran on T191bsqW (01.219.028, Dec 3 2026 20:18:17)
> with the v4.0d play env (the control env + 7 play lines), not on the alpha T186 + the control env. The numbers hold for
> that build only: this informs, but it can't close a roadmap item, settle a switch or count toward phase 4. Park wait is
> redone on the agreed base. See docs/Vampinity/BASE-CHECK-2026-12-10.md.

*9 Dec 2026. Runs: pw8d (run2634-2646), pw8e (run2656-2668), pw8f (run2670-2675) and pw8g (run2688-2695, this PR).
pw8d, pw8e and pw8f are in PR #91.*

`EDEN_UP_L1639_PARK_WAIT=1` (a port of Lichii PR #1639): while a frame fence is waited on, the vi2 service thread parks
instead of staying busy. Off unless set. It is not a translation input, so the shader store is the same with it on.

## The setup

Base PS5, docked, 1x, firmware 12.40, build T191bsqW, the test copy of the warm store (`prep_5093ab9e`, reused in every
start), our short gate walk (lk, 300 s). K = the live play env (v4.0d) plus the harness lines (`EDEN_TEST_DISCARD_SAVE=1`, the boot and script lines) and one
log-only line (`EDEN_UP_GPU_PASS_TIME=1`); P = K + the park wait line.
K and P alternate. The first K of each sitting is a warm-up and isn't counted (pw8g's run2688 is that K1). The third sitting was split over two
loads: pw8f ran P1-P3 with K2-K3, and pw8g ran K4-K7 with P4-P6. **pw8f's runs are marked "not counted" in PR #91
because that load stopped early; pw8g finished the sitting, and they count in the pooled read below.**

## The result (field fps median per start; the table gives the median of those per-start medians)

| Sitting | P (park wait) | K (control) | Every P above every K |
|---|---|---|---|
| pw8d | 20.5 (6; 20.4-20.7) | 18.05 (6; 17.6-18.4) | yes |
| pw8e | 20.6 (6; 20.5-21.2) | 18.2 (6; 17.6-18.5) | yes |
| pw8f + pw8g | 20.4 (6; 20.0-20.7) | 18.05 (6; 17.7-18.3) | yes |
| **pooled** | **20.55 (18; 20.0-21.2)** | **18.10 (18; 17.6-18.5)** | **yes** |

## Two costs

- **Memory and picture, in the first sitting only.** In pw8d, 2 of 6 P starts (P5 run2643, P6 run2645) had more refused
  images than the K starts around them (+5.5 and +10.5), and the same two showed broken frames (garbage; P5 also a
  dropout). P6's worst frame was 3,438 ms. In pw8e and in the third sitting, 0 of 12 P starts showed either. 0 of 18
  counted K starts showed junk. Why only the first sitting (a boot effect, the test copy, or chance) isn't known.
  Refused images still lean the same way in sittings 2-3: P 11 against K 3 over the counted starts (pw8e P 2 v K 0,
  pw8f P 7 v K 1, pw8g P 2 v K 2; pw8f P1 and P2 had 3 each); not significant (p about 0.14). Separately, tr1's K2
  (run2682, a control without park wait, on the trace build T191bsqWt) had one garbage event with 5 refused images: on
  another build, but it shows garbage can come without park wait. (Both pointed out by GrowingBlackBeans in #96.)
- **A longer worst frame.** The slowest single frame of a start, median per sitting, P against K: pw8d 808 v 744 ms
  (P up to 3,438, K up to 2,429), pw8e 718 v 705, third sitting 960 v 726 (P 689-1,553, K 701-779). Pooled 796 v 721.
  Field fps was the pre-registered measure; this one is reported because it is what a player would notice.

## Not covered

- Handheld: all three sittings were docked.
- Door and indoor loads with park wait alone. On 15 Nov (T188) it ran together with 12 other new lines and that arm got
  through the load 1 time in 3 against 3 of 3 for its control; the arm couldn't tell its lines apart, so that isn't
  pinned on park wait, but it isn't cleared either.
- Long play: each start is 300 s of a fixed walk.
- Six P starts a sitting is a screen. The play settings haven't changed; whether park wait goes into them is a separate decision.
