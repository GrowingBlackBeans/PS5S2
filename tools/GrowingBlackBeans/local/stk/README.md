# stk — the shared scorer under the run contract

waveydude's scorer with the run-contract changes in `CHANGES.md` (his originals in `original/`).

    python3 -I stk_score.py RUN [RUN ...] --alpha-env <alpha env.txt> [--format csv] [--out FILE]
    python3 -I stk_index.py --roots <runs root> [--out scores.csv]
    STK_TEST_GHB=<GreenHatBoy clone> python3 -I -m unittest discover -s tests -v

`runfolder.py` reads any run folder; `windows.json` holds the routes' scoring windows. Standard library
only; reads, never writes except `--out`.
