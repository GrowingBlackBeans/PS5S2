# a186-gbb3: the alpha (T186) + waveydude's depth recheck, for play (25 Nov 2026)

**For runPlay8 only. Never share it.** It forces the alpha's shader-store id (the generator's TEST ONLY flag), so a store
written by it claims an id its code didn't earn. That's sound here, because no shader-translation code changed, but the
build isn't the control and its runs never pool with control rows.

| | |
|---|---|
| Version | `01.219.929` (the alpha's own is `01.219.028`) |
| Code | the alpha's tree (`b61e7cd9…`, GHB `source/` chain) + waveydude's 1211 flash counter (off unless set, as in a186-gbb2) + **1290, waveydude's depth recheck**: his `depth-feedback-recheck.patch` from PR 34 / his `green-hat-boy-t186-fixes` kit, unchanged (sha256 `a957490d…`), applied with a line offset only |
| The switch | `EDEN_UP_DEPTH_FEEDBACK_RECHECK=1`: `CheckFeedbackLoop` re-tests each draw's bound views instead of reusing the cached answer when the serials match, so a draw whose bound depth view changed gets its feedback barrier. Unset, the build behaves as the alpha |
| Store id | forced to `7f9773909a21e3689fd7c18d27a3c10c`, the alpha's (configure: `FORCED ... (test build)`; build: `src7f97…, files 418`). Your warm store `prep_5093ab9e` should load: the first boot must read `reused` with 80,770 pipelines |
| Checked | `BUILD-EXIT=0`; the switch name and the store id are in `eboot.bin`; neither play8 line is in `TranslationSwitches`. **Not yet run on the console** |
| eboot sha256 | `7202fb5e955087b1…` |
| Source | container `eps5-build`, `/work2/alpha-t186`, branch `alpha-t186-play`, commit `228171e`; pushed nowhere (bundle below) |
| Symbols | `/work2/keep/a186-gbb3-llvm-pie.elf`, copied to `eps5-build-tree/symbols/` (sha256 `b5050375…`) |
| Build log | container `/work2/build-a186-gbb3.log` |

**Install:** close the app, copy this `PPSA98515/` over the app's folder (saves and menu settings stay on the console),
then runPlay8's env over `PPSA98515/env.txt`. Skip the update it offers, as with the alpha. **Before any measured
start, put `alpha-T186/PPSA98515` back.**
