# Park wait, docked: about +2.4 fps on the field walk over three sittings, with two costs to know

*9 Dec 2026. Runs: pw8d (run2634-2646), pw8e (run2656-2668), pw8f (run2670-2675) and pw8g (run2688-2695, this PR).
pw8d, pw8e and pw8f are in PR #91.*

`EDEN_UP_L1639_PARK_WAIT=1` (a port of Lichii PR #1639): while a frame fence is waited on, the vi2 service thread parks
instead of staying busy. Off unless set. It is not a translation input, so the shader store is the same with it on.

## The setup

Base PS5, docked, 1x, firmware 12.40, build T191bsqW, the test copy of the warm store (`prep_5093ab9e`, reused in every
start), our short gate walk (lk, 300 s). K = the live play env (v4.0d) plus two test lines; P = K + the park wait line.
K and P alternate. The first K of each sitting is a warm-up and isn't counted. The third sitting was split over two
loads: pw8f ran P1-P3 with K2-K3, and pw8g ran K4-K7 with P4-P6. **pw8f's runs are marked "not counted" in PR #91
because that load stopped early; pw8g finished the sitting, and they count in the pooled read below.**

## The result (field fps median, per start)

| Sitting | P (park wait) | K (control) | Every P above every K |
|---|---|---|---|
| pw8d | 20.5 (6 starts) | 18.0 (6) | yes |
| pw8e | 20.8 (6) | 18.2 (6) | yes |
| pw8f + pw8g | 20.4 (6) | 18.0 (6) | yes (P lowest 20.0, K highest 18.3) |
| **pooled** | **20.5 (18; 20.0-21.2)** | **18.1 (18; 17.6-18.5)** | **yes** |

## Two costs

- **Memory and picture, in the first sitting only.** In pw8d, 2 of 6 P starts (P5 run2643, P6 run2645) had more refused
  images than the K starts around them (+5.5 and +10.5), and the same two showed broken frames (garbage; P5 also a
  dropout). P6's worst frame was 3,438 ms. In pw8e and in the third sitting, 0 of 12 P starts showed either. 0 of 18
  counted K starts showed junk. Why only the first sitting (a boot effect, the test copy, or chance) isn't known.
- **A longer worst frame.** In the third sitting the slowest single frame of a start was 689-1,553 ms with P (median about
  960) against 701-779 ms for K (median about 730). Field fps was the pre-registered measure; this one is reported because
  it is what a player would notice.

## Not covered

- Handheld: all three sittings were docked.
- Door and indoor loads with park wait alone. On 15 Nov (T188) it ran together with 12 other new lines and that arm got
  through the load 1 time in 3 against 3 of 3 for its control; the arm couldn't tell its lines apart, so that isn't
  pinned on park wait, but it isn't cleared either.
- Long play: each start is 300 s of a fixed walk.
- Six P starts a sitting is a screen. The play settings haven't changed; whether park wait goes into them is a separate decision.
