# Cycles (b): each full re-run of the evaluation, what it changed in CURRENT.md, and why

Append only. Each entry:
- the cycle name;
- the snapshot (manifest name, GHB commit, distinct runs);
- the brief versions used;
- what moved in (a), claim by claim, with the cause of each move: **new runs**, **a tool fix**, **a method change**
  (seam map, rubric, briefs) or **a reading error corrected**;
- the alignment score from step 5.

## Cycle 0: 4 Dec 2026, speed only, before the pipeline
- **Snapshot:** none at the time. The read ran from a local session folder (not shared). `snapshots/2026-12-04-1` reproduces
  its run set (2,026 distinct runs, GHB 9fe40ae), with the STK's GPU-time fix applied.
- **Briefs:** a session brief for the corpus analysis (local; the forerunner of `domain-speed-v1`).
- **Analysts:** Claude and Fable, apart. No sealed read; no smooth or stable.
- **What it set in (a):** the speed claims now in CURRENT.md.
- **Corrections it made to earlier documents:**
  - "field walk 67 ms, back 37, GPU 38-41" were after-the-black figures (a reading error: wrong place name). Corrected
    in our local primer and overview.
  - "EDEN_GPU_TIME overcounts" was retracted.
- **Tool fixes during the cycle:**
  - eglog's GPU-time placement (cold starts read 1-12 ms instead of ~30). Fixed and tested, and the corpus rerun.
  - Content de-duplication: 220 copies that name and stamp missed.
- **Alignment:** not scored (no rubric yet). The comparison found the same conclusion on every point, with differences
  of population only (in our local session notes).

## Cycle 1: 4 Dec 2026, the first full cycle (complete)
- **Snapshot:** 2026-12-04-2 (2,026 distinct runs, GHB 9fe40ae). After two key fixes found in step 3, 2026-12-04-3
  (2,014 distinct, keyed by path; 232 content copies).
- **Briefs:** COMMON-v1, holistic-sealed-v1 (approved by the key holder), domain-speed/smooth/stable-v1, join-v1.
- **Analysts:**
  - Fable A, sealed at 16:37, plaintext sha256 4d3dee137a301672 (reported in its final reply), to the key holder's
    key with fingerprint f376f70f17ada237 (`seal.py fingerprint`). `seal.py verify cycle-1 --expect 4d3dee137a301672
    --key-fp f376f70f17ada237` passes on the opened archive;
  - Claude, three domains;
  - Fable B, three domains.
  Nothing passed between them.
- **Independence caveats:**
  - Claude can't un-know earlier work.
  - Fable A's launch context carried a one-line index of project notes (declared unused). It listed `sealed/` once
    before its folder existed.
  - Fable B read the GHB anatomy README (to run the crash census) and LOGS.md, which hold earlier findings
    (declared, not cited).
- **Tool faults found:**
  - the snapshot's id|source key (fixed: by path);
  - eglog hides windows with a frame of 500 ms or more from `hitches()`;
  - eglog's cause rule is degenerate under full wait;
  - the scorer misses `crash-summary*.txt`;
  - `has_gpupass` and `has_listwait` are always 0.
  The last four are open.
- **Corrections inside the cycle:** Claude's smooth v1 → v2 (stall windows included; the shader share 73% → 56%; the
  "B builds" claim split by firmware).
- **Join:** `cycles/cycle-1/join/` (15 claims).
- **Step 5:** the key holder (GrowingBlackBeans) unsealed it (it matches its seal), then checked and approved the cut and the matches.
  - **Alignment 88%:** 10 agree, 3 partly agree, 0 disagree, of 13 matched; 2 one-sided on the join's side.
  - The sealed read's blind spots for the domain briefs: session length, memory against steady speed, free play
    against the route, fragmentation at the wall, the cost of a build after the load, and the 1% low against the
    refresh.
  - Two more tool faults it found, both checked: the era function misfiles 758 runs; "warm" includes 44 runs whose
    driver cache wasn't loaded.
- **What moved in CURRENT.md (cycle 0 → 1):**
  - **New:** the smooth and stable domains; the holistic table; the tension map.
  - **Speed:** unchanged in substance. The alpha field-route n rose from 466 to 484 (the key fix); the GPU-time fix
    moved the walk from 29.2 to 30.1 ms; "the back ~0.2 ms per thousand words" was added (method: new readers).
  - **Cause of each move:**
    - new domains, from a method change (briefs v1);
    - n, from a tool fix;
    - the walk's spike size (smooth v1 → v2), from a reading error corrected.
- **For cycle 2:**
  - Fix the era function, the cache class, eglog's 500 ms "load" label and its cause rule, the scorer's missed crash
    summaries, and `has_gpupass`/`has_listwait`.
  - Move the I1 readers and a runner-record reader into the STK.
  - Add the blind spots to the domain briefs (v2).

## Between cycles 1 and 2: tool and method fixes (4 Dec 2026 evening)
These change what the next cycle reads. Snapshot **2026-12-04-4** is the first made with all of them.

**STK:**
- eglog `Run.hitches()` uses a relative rule, as revised in #66: a frame ≥ 100 ms and ≥ 2× the window's mean without that frame; stall windows (a frame of 500 ms or more, 20+ frames) reported as "stall or short load"; "GPU thread behind" when the wait is ≥ 100 ms, or ≥ 20 ms and 1.5× the usual wait nearby (the play windows within 60 s). (A first draft, 2.5× the mean with the worst
  frame, was replaced in review before cycle 2.) Test: `tests/test_hitch_rule.py`; `test_eglog` updated.
- The scorer reads `crash-summary*.txt`: 5 crashed GHB runs that were scored "unknown" (test
  `test_crash_summary.py`; 156/156 suite tests pass).
- **New readers:** `eglog/probes.py` (from I1) and `stk/runner_record.py` (from Fable B's cycle-1 read).

**Snapshot tools:**
- **Era rule v2:** "unidentified" fell from 715 to 2 run-places' runs; era D rose to 806; 11 more alpha runs were
  recognised.
- **Cache split:** "warm store, driver cold", 20 alpha field-route runs that walk at 13.1 fps.
- **Instrument flags:** from env switches and proof lines.
- **The groups' hitch share** reads eglog's own hitch flag per window (`corpus_read.py`), so it follows eglog's rule.
- **Path keys** (already in 2026-12-04-3).

**Briefs and maps:**
- COMMON, domain and join briefs are now v2 (the cycle-1 blind spots added).
- The seam map is v2.
- The sealed brief for cycle 2 is holistic-sealed-v2, approved by the key holder on 5 Dec.

**Effect on CURRENT.md (cycle 1):** none rewritten. These change groupings at the edges (older eras, cold-like runs),
not the alpha's warm field-route figures: walk 18.45 fps, back 30.4, GPU 30.1 on 449 warm runs. Cycle 2 will restate
CURRENT.md on them.

## Correction at the 4 Dec close (no cycle)
- **CURRENT.md, stable:** "runPlay7 crashed ~50 min in" was dated 4 Dec. The crash is runPlay7 of 22 Nov (a reused
  name). Today's runPlay7 has no logs on disk. The row is corrected; the claim's substance stands.
- **Cause:** a reading error by Claude, of the kind the path-key fix guards against in the tools (a name used twice).

## Corrections after Vampinity's PR reviews (4 Dec night, no cycle)
- **After the black, GPU time:** both timers give ~42 ms on the scorer's window (42.3-42.8 by the pass timer in S1-S4).
  The "35 ms by the pass timer" came from `instruments.py`'s own window (line 92 to script_end), which took in the load.
  CURRENT.md's speed row and open question 4 are corrected; `eglog/probes.py` now uses the scorer's window.
- **DG:** the control with fault waits over 2 s is C12 (2,013 and 2,094 ms), not C11. The batch barely exercised G.
- **eglog's GPU placement fit** landed about one window early on ties. Fixed (#65 review); per-window GPU values move
  by about a window, the medians barely.
- **The hitch rule** is revised (#66 review): 2× the mean without the worst frame, stalls with 20+ frames, a local usual
  wait. Cycle 2 reads with it.
