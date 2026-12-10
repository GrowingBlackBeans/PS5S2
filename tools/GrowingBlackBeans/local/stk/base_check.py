#!/usr/bin/env python3
"""base_check: is a run on the control's base?

A post-alpha roadmap result (phase 4 onwards) counts only if each start ran on the control's base:
the alpha T186 eboot, and the control env changed by the test's own lines and nothing else.
This tool says, per start, whether that holds, and why not when it doesn't.

    python3 -I base_check.py RUN [RUN ...] --alpha-env PATH [--arm LINE ...] [--arm-map JSON] [--json]

What it checks, per start:
  - build: the boot trace's version line with its compile time must be the alpha's,
    "01.219.028 (Nov 14 2026 23:24:15)". Every T-build since keeps the version number 01.219.028,
    so the compile time is what tells them apart. Never accept a build by its version number alone.
  - env: every line that differs from the alpha's own env.txt must be either
      * EDEN_GUEST_SWAP_AHEAD_MIB=2048 on firmware 13.x (the release notes' value; 12288 elsewhere), or
      * one of the test's own lines, taken from the batch's frozen rules only: --arm NAME (every start), or
        --arm-map FILE, a JSON object {run folder name: [line, ...]} that the batch's tooling writes from its frozen
        rules (after.py does). A run's own declared.json is never the source: a run could declare itself onto the
        base. It is still read, and a line it declares that the rules don't give it makes the run OFF BASE.
        (Vampinity's review of GHB PR #105, 10 Dec.)
    The harness lines (EDEN_TEST_SCRIPT, EDEN_TEST_BOOT, EDEN_TEST_DISCARD_SAVE) are ignored.
  - firmware and console mode are reported, never failed: 12.40 and docked are agreed bases.
  - the build is the alpha T186 on every firmware. T186W with EDEN_UP_W_HEAP_RESERVE_FIX=1 is not a 12.x base
    (decided 10 Dec, point 2 of the review of GHB PR #105).

One exception: a test build made from the alpha's source plus the test's own code only, off unless set (our
a186-gbbN line), passes with --allow-build "<its version line>" when the batch's frozen rules name it. A play build
never qualifies: its env sets lines the control doesn't, and the env check fails it anyway.

Verdicts: "control base" (no changes), "control base + arm" (only the test's lines), or "OFF BASE"
with the reasons. Exit status 1 if any start is off base, 2 on a usage error.

Why this exists (10 Dec 2026): phase 4 kits run on a play build and play env (T191bsqW + v4.0d: seven
extra lines) were counted toward the roadmap and approved in review without anyone checking the base.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from stk_score import HARNESS_KEYS, parse_env_text, score_run  # noqa: E402

ALPHA_BUILD = "01.219.028 (Nov 14 2026 23:24:15)"
SWAP_KEY = "EDEN_GUEST_SWAP_AHEAD_MIB"


def line_name(line: str) -> str:
    return line.split("=", 1)[0].strip()


def declared_arm_lines(run: Path) -> set[str]:
    p = run / "declared.json"
    if not p.is_file():
        return set()
    try:
        d = json.loads(p.read_text(errors="replace"))
    except json.JSONDecodeError:
        return set()
    names = {line_name(x) for x in d.get("arm_lines") or []}
    arm = d.get("arm") if isinstance(d.get("arm"), dict) else {}
    for k in ("lines_removed", "lines_added", "lines"):
        names |= {line_name(x) for x in arm.get(k) or []}
    return names


def judge(build_key: str | None, firmware: str | None, env: dict[str, str], alpha_env: dict[str, str],
          arm: set[str], alpha_build: str = ALPHA_BUILD, allow_builds: frozenset = frozenset()) -> dict:
    """The pure rule. -> {verdict, on_base, reasons, arm_seen, extra}"""
    reasons = []
    if not build_key:
        reasons.append("build unknown (no version line in the boot trace)")
    elif build_key != alpha_build and build_key not in allow_builds:
        reasons.append(f"build {build_key}, not the alpha {alpha_build}")
    if not env:
        reasons.append("env unknown (no env.txt)")
    diffs = sorted(k for k in set(env) | set(alpha_env)
                   if k not in HARNESS_KEYS and env.get(k) != alpha_env.get(k))
    extra, arm_seen = [], []
    for k in diffs:
        if k == SWAP_KEY and env.get(k) == "2048" and (firmware or "").startswith("13."):
            continue
        if k in arm:
            arm_seen.append(k)
            continue
        v = env.get(k)
        extra.append(f"{k}={v}" if v is not None else f"{k} (missing; the alpha has {alpha_env.get(k)})")
    if extra:
        reasons.append("lines not the test's own: " + ", ".join(extra))
    on_base = not reasons
    verdict = ("control base + arm" if arm_seen else "control base") if on_base else "OFF BASE"
    return {"verdict": verdict, "on_base": on_base, "reasons": reasons, "arm_seen": arm_seen, "extra": extra}


def check_run(run: Path, alpha_env_path: Path, cli_arm: set[str], alpha_build: str = ALPHA_BUILD,
              allow_builds: frozenset = frozenset(), arm_map: dict | None = None) -> dict:
    s = score_run(run, alpha_env_path)
    alpha_env, _ = parse_env_text(alpha_env_path.read_text(errors="replace"))
    envp = run / "env.txt"
    env = parse_env_text(envp.read_text(errors="replace"))[0] if envp.is_file() else {}
    arm = set(cli_arm) | set(arm_map.get(run.name, ()) if arm_map else ())
    out = judge(s.get("build_key"), s.get("firmware"), env, alpha_env, arm, alpha_build, allow_builds)
    undeclared = sorted(declared_arm_lines(run) - arm)
    if undeclared:
        out["on_base"] = False
        out["verdict"] = "OFF BASE"
        out["reasons"].append("declared.json claims lines the frozen rules don't give this run: " + ", ".join(undeclared))
    if s.get("build_key") in allow_builds and out["on_base"]:
        out["verdict"] += " (allowed test build)"
    out.update(run=str(run), build=s.get("build_key"), firmware=s.get("firmware"),
               mode=s.get("mode_resolution") or None)
    return out


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description="Is each start on the control's base (alpha T186 + control env)?")
    ap.add_argument("runs", nargs="+")
    ap.add_argument("--alpha-env", required=True, help="the alpha's env.txt (alpha-T186/PPSA98515/env.txt)")
    ap.add_argument("--arm", action="append", default=[], help="a line the test itself changes (NAME or NAME=value)")
    ap.add_argument("--arm-map", help="JSON {run folder name: [line, ...]} from the batch's frozen rules")
    ap.add_argument("--alpha-build", default=ALPHA_BUILD)
    ap.add_argument("--allow-build", action="append", default=[],
                    help="a test build's version line, allowed only when the batch's frozen rules name it: the alpha's "
                         "source plus the test's own code, off unless set (our a186-gbbN line)")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    ae = Path(a.alpha_env)
    if not ae.is_file():
        print(f"base_check: no alpha env at {ae}", file=sys.stderr)
        return 2
    arm = {line_name(x) for x in a.arm}
    amap = None
    if a.arm_map:
        amap = {k: {line_name(x) for x in v} for k, v in json.loads(Path(a.arm_map).read_text()).items()}
    rows = [check_run(Path(r), ae, arm, a.alpha_build, frozenset(a.allow_build), amap) for r in a.runs]
    if a.json:
        print(json.dumps(rows, indent=1))
    else:
        for r in rows:
            name = Path(r["run"]).name
            line = f"{name}: {r['verdict']}"
            if r["arm_seen"]:
                line += f" ({', '.join(r['arm_seen'])})"
            line += f"  [firmware {r['firmware']}]"
            print(line)
            for why in r["reasons"]:
                print(f"    {why}")
        off = sum(not r["on_base"] for r in rows)
        print(f"{len(rows) - off} of {len(rows)} on the control's base" + (f"; {off} OFF BASE" if off else ""))
    return 1 if any(not r["on_base"] for r in rows) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
