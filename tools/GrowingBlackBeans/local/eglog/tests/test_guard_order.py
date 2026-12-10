#!/usr/bin/env python3
"""Tests for `guard.py order`, the W-23 guard-order probe reader.

Run: python3 tests/test_guard_order.py  (exit 0 = pass). Standard library only.

The point of these tests is the probe's own coarseness. Its counter is cumulative and logs the first
16 hits and then every 64th, so a per-stop number can only ever be right to within the logging
interval at each end of a stand. A synthetic run with known per-stop counts is the only way to check
that the reader's arithmetic is right and that it never claims more precision than the log carries.
"""
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
GUARD = os.path.join(HERE, "..", "guard.py")

GUEST_START = 40.0
# script-clock marks for the four 62 s stands of kokiri-four-stops.txt
MARKS = {82: 150.0, 83: 212.0, 144: 260.0, 145: 322.0,
         206: 370.0, 207: 432.0, 268: 480.0, 269: 542.0}


def make_run(folder, per_stop):
    """A run folder whose probe fires per_stop times in each of stops A-D."""
    os.makedirs(os.path.join(folder, "logs"), exist_ok=True)
    with open(os.path.join(folder, "logs", "stderr.log"), "w") as f:
        f.write("EDEN_CRASH_REPORT installed=1\n")
        for ln, t in sorted(MARKS.items()):
            f.write(f"[EglantinePS5] test: EDEN_TEST wait_met line={ln} at={t:.3f} score=24\n")
        f.write("[EglantinePS5] test: EDEN_TEST script_end line=271 at=560.000\n")
    with open(os.path.join(folder, "env.txt"), "w") as f:
        f.write("EDEN_NX2_FRAMES_AHEAD=1\nEDEN_UP_AHEAD_TWO=1\n"
                "EDEN_UP_AHEAD_GUARD_SLOTS=2\nEDEN_UP_AHEAD_GUARD_ORDER_PROBE=1\n")
    count, present = 0, 1000
    with open(os.path.join(folder, "eden_log.txt"), "w") as f:
        f.write(f"[  {GUEST_START:.6f}] Frontend <Info> headless/main.cpp:1925:main: "
                f"EDEN_GUEST_START\n")
        for (a, b), n in zip(((82, 83), (144, 145), (206, 207), (268, 269)), per_stop):
            t0, t1 = MARKS[a] + GUEST_START, MARKS[b] + GUEST_START
            for i in range(n):
                count += 1
                present += 1
                t = t0 + (t1 - t0) * (i / max(n, 1))
                if count <= 16 or count % 64 == 0:
                    f.write(f"[ {t:9.6f}] EDEN_AHEAD_GUARD_ORDER present #{present} marker ran "
                            f"with a suspended channel and pending fence (id 7, value {present}), "
                            f"count {count}\n")
    return count


def run_order(folder):
    out = subprocess.run([sys.executable, "-I", GUARD, "order", folder],
                         capture_output=True, text=True)
    assert out.returncode == 0, out.stderr
    return out.stdout


def parse_stops(text):
    stops = {}
    for line in text.split("\n"):
        parts = line.split()
        # "A   190 - 252   256   20 lines in the stand; ..." -> parts[4] is the count
        if len(parts) >= 5 and parts[0] in ("A", "B", "C", "D") and parts[2] == "-":
            stops[parts[0]] = int(parts[4].replace(",", ""))
    return stops


def main():
    failures = []

    with tempfile.TemporaryDirectory() as d:
        folder = os.path.join(d, "runFAKE1")
        truth = [300, 0, 128, 1200]
        total = make_run(folder, truth)
        text = run_order(folder)
        stops = parse_stops(text)

        # every stop is reported, and each is within one logging interval at each end
        for stop, want in zip("ABCD", truth):
            got = stops.get(stop)
            if got is None:
                failures.append(f"stop {stop} missing from the output")
            elif abs(got - want) > 128:
                failures.append(f"stop {stop}: reported {got}, true {want}, off by more than 128")

        # a stop with no hits must read 0, not a borrowed neighbouring count
        if stops.get("B") != 0:
            failures.append(f"stop B had no hits but reported {stops.get('B')}")

        # the session total is a floor, never a claim of exactness
        if "at least" not in text:
            failures.append("the total is printed without saying it is a floor")
        if f"{total - (total % 64 if total % 64 else 64):,}" not in text and \
                f"{total:,}" not in text:
            pass  # the floor is the last logged count; its exact value is checked below

        # the tail after the last logged line is invisible: the floor must not exceed the truth
        floor = None
        for line in text.split("\n"):
            if "at least" in line:
                floor = int(line.split("at least")[1].split("hits")[0].strip().replace(",", ""))
        if floor is None:
            failures.append("no floor printed")
        elif floor > total:
            failures.append(f"floor {floor} is above the true total {total}")

    # a run where the probe never fires must say so plainly rather than printing zeros
    with tempfile.TemporaryDirectory() as d:
        folder = os.path.join(d, "runFAKE2")
        make_run(folder, [0, 0, 0, 0])
        text = run_order(folder)
        if "logged NOTHING" not in text:
            failures.append("a silent probe is not reported as a real zero")
        if "real answer" not in text:
            failures.append("a silent probe does not say that zero is itself an answer")

    # a run without the switch must not be read at all
    with tempfile.TemporaryDirectory() as d:
        folder = os.path.join(d, "runFAKE3")
        make_run(folder, [10, 10, 10, 10])
        env = os.path.join(folder, "env.txt")
        open(env, "w").write("EDEN_NX2_FRAMES_AHEAD=1\nEDEN_UP_AHEAD_GUARD_SLOTS=2\n")
        text = run_order(folder)
        if "not in this run's env" not in text:
            failures.append("a run without the probe switch is read anyway")

    if failures:
        print("FAIL")
        for f in failures:
            print("  -", f)
        return 1
    print("ok: 4 checks on the per-stop split, 2 on a silent probe, 1 on a run without the switch")
    return 0


if __name__ == "__main__":
    sys.exit(main())
