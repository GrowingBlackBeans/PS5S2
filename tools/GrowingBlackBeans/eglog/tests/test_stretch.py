#!/usr/bin/env python3
"""A synthetic test for stretch.py (review of #92: it was only tested against a real run with GBB_CONTROL_RUN set).
Run: python3 -I tests/test_stretch.py"""
import os, sys, tempfile
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import stretch  # noqa: E402


def main():
    d = tempfile.mkdtemp()
    stderr = [
        "[EglantinePS5] test: EDEN_TEST wait_met line=46 at=100.0 score=-9 looks=12",
        "[EglantinePS5] test: EDEN_TEST wait_met line=92 at=160.0 score=-11 looks=17",
        "[EglantinePS5] test: EDEN_TEST script_done at=400.0",
    ]
    # app clock = script clock + the guest start (4.0 s): walk 112-164, black at 164, script_done 404
    eden = ["[   4.000000] EglantinePS5: EDEN_GUEST_START"]
    for t, fps in [(150, 18), (165, 60), (175, 60), (180, 9), (185, 4), (190, 12), (300, 14), (420, 14)]:
        eden.append("[ %10.6f] nx2:vi2 5 s: %d frames, %.1f fps" % (t, fps * 5, fps))
    with open(os.path.join(d, "stderr.log"), "w") as f:
        f.write("\n".join(stderr) + "\n")
    with open(os.path.join(d, "eden_log.txt"), "w") as f:
        f.write("\n".join(eden) + "\n")
    s = stretch.stretches(d, assume_field=True)
    none = stretch.stretches(d, assume_field=False)   # no script.txt and no --assume-field: no places
    checks = [
        ("guest start read", s["guest_start"] == 4.0),
        ("walk: 8 s after line 46 to line 92", s["walk"] == (112.0, 164.0)),
        ("after: 70 s past the load's low (185) to script_done + 10", s["after"] == (255.0, 414.0)),
        ("load: the black to the after window", s["load"] == (164.0, 255.0)),
        ("which: each stretch, and outside", [stretch.which(t, s) for t in (120, 200, 300, 500)] ==
         ["walk", "load", "after", None]),
        ("an unchecked folder gets no stretches without assume_field", set(none) == {"guest_start"}),
    ]
    for n, ok in checks:
        print(("ok   " if ok else "FAIL ") + n)
    print(f"{sum(ok for _, ok in checks)} of {len(checks)} pass")
    return 0 if all(ok for _, ok in checks) else 1


if __name__ == "__main__":
    sys.exit(main())
