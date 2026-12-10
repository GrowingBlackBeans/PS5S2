# PS5S2

PS5S2 is GrowingBlackBeans' copy of **Green Hat Boy** (Vampinity/GreenHatBoy), with our own working material added.
It keeps the whole history, and every author's work keeps its author and credit. It is under the same licence,
GPL-3.0 (`LICENSE`).

## What's in it
- **Green Hat Boy's history:** every branch and tag, every commit, with authors, dates and messages as they were.
  Commit ids differ from the original because some content was taken out (below).
- **Our local work** (the last commit on `main`):
  - `docs/GrowingBlackBeans/package/`: the standing docs, i.e. the project overview, the technical guide, the
    measuring rules, builds, stops and the route plan;
  - `docs/GrowingBlackBeans/builds/`: notes for our a186 and gbb10 builds;
  - `tools/GrowingBlackBeans/local/`: our copies of the log toolkit (eglog, stk), the steering tools, the control env,
    the phase 4 batch kit and its rules, and the runner copy with its batch tooling.
- **The source:** a companion repository, `PS5S2-source`. It holds the T-build line (Vampinity/Eglantine-PS5-, GPL-3.0)
  and our own build branches under `growingblackbeans/`. The emulator core is the `Eglantine` submodule, a pointer to
  its public repository.
- **Releases:** our builds a186-gbb3, a186-gbb4, a186-gbb5 and t134-gbb10, each with its symbols.

## What was taken out, and why
- **Anything from a game, or produced from one.** No game files, keys, shader stores, driver caches, captures,
  screenshots, frames or saves, in any commit. Taken out of the history:
  - glitch screenshots and a field picture;
  - the flash-grid files;
  - the minimap points picture;
  - five play screenshots from the source.

  The route scripts' LOOK lines are small pixel grids cut from screenshots. Every grid is replaced by
  `<w>x<h>:removed`, in scripts, logs and run records, so a route script here reads correctly but doesn't run as it
  stands. Unit tests keep their made-up grids.
- **Anything private:** personal details, local paths, home and cable network addresses, console user numbers and
  save-profile ids. A collaborator's private repository is not named. Team-only releases are left out.
- **Working notes:** session transcripts, briefs and drafts stay with their authors.

## Bring your own
This repository is emulator work and test logs. It contains no game and links to none. Everyone uses
their own copies of their games, and their own keys.

## Credit
Green Hat Boy is Vampinity's, made together with GrowingBlackBeans and waveydude (`CREDITS.md`). It builds on
viejunerd's EglantinePS5 NUP build, heydemoura's EglantinePS5 and the Eglantine emulator core.
