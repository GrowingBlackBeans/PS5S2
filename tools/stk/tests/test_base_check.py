"""Tests for base_check.py: the rule on its own, then real run folders when they are on disk."""
import glob
import os
import subprocess
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
from base_check import ALPHA_BUILD, judge  # noqa: E402

# The run-folder tests need a package with the alpha env and L5S1 runs: GBB_PKG=<folder> (skipped without it).
PKG = Path(os.environ.get("GBB_PKG", "/nonexistent"))
ALPHA_ENV = PKG / "alpha-T186/PPSA98515/env.txt"
ALPHA = {"EDEN_GUEST_SWAP_AHEAD_MIB": "12288", "EDEN_STREAM_RING_MIB": "64", "EDEN_PS5_LAZY_PRESENT": "1"}


class Rule(unittest.TestCase):
    def test_unchanged_control_passes(self):
        r = judge(ALPHA_BUILD, "12.40", dict(ALPHA), ALPHA, set())
        self.assertEqual(r["verdict"], "control base")

    def test_swap_2048_ok_on_13x_only(self):
        env = dict(ALPHA, EDEN_GUEST_SWAP_AHEAD_MIB="2048")
        self.assertTrue(judge(ALPHA_BUILD, "13.60", env, ALPHA, set())["on_base"])
        self.assertFalse(judge(ALPHA_BUILD, "12.40", env, ALPHA, set())["on_base"])

    def test_harness_lines_ignored(self):
        env = dict(ALPHA, EDEN_TEST_SCRIPT="x.txt", EDEN_TEST_BOOT="1", EDEN_TEST_DISCARD_SAVE="1")
        self.assertTrue(judge(ALPHA_BUILD, "13.60", env, ALPHA, set())["on_base"])

    def test_arm_line_removed_or_added(self):
        env = {k: v for k, v in ALPHA.items() if k != "EDEN_PS5_LAZY_PRESENT"}
        r = judge(ALPHA_BUILD, "13.60", env, ALPHA, {"EDEN_PS5_LAZY_PRESENT"})
        self.assertEqual((r["verdict"], r["arm_seen"]), ("control base + arm", ["EDEN_PS5_LAZY_PRESENT"]))
        r = judge(ALPHA_BUILD, "12.40", dict(ALPHA, EDEN_UP_L1639_PARK_WAIT="1"), ALPHA, {"EDEN_UP_L1639_PARK_WAIT"})
        self.assertTrue(r["on_base"])

    def test_undeclared_line_fails(self):
        r = judge(ALPHA_BUILD, "12.40", dict(ALPHA, EDEN_UP_W_HEAP_RESERVE_FIX="1"), ALPHA, set())
        self.assertEqual(r["verdict"], "OFF BASE")
        self.assertIn("EDEN_UP_W_HEAP_RESERVE_FIX=1", r["extra"])

    def test_same_version_number_other_build_fails(self):
        r = judge("01.219.028 (Dec  3 2026 20:18:17)", "12.40", dict(ALPHA), ALPHA, set())
        self.assertFalse(r["on_base"])
        self.assertIn("not the alpha", r["reasons"][0])

    def test_t186w_with_heap_fix_is_not_a_base_on_any_firmware(self):
        t186w = "01.219.028 (Nov 27 2026 12:00:00)"  # any build that isn't the alpha's compile time
        env = dict(ALPHA, EDEN_UP_W_HEAP_RESERVE_FIX="1")
        for fw in ("12.40", "13.60"):
            self.assertFalse(judge(t186w, fw, env, ALPHA, set())["on_base"])
            self.assertFalse(judge(t186w, fw, env, ALPHA, {"EDEN_UP_W_HEAP_RESERVE_FIX"})["on_base"])

    def test_allowed_test_build_passes_only_when_named(self):
        tb = "01.219.028 (Dec  6 2026 10:00:00)"
        self.assertFalse(judge(tb, "13.60", dict(ALPHA), ALPHA, set())["on_base"])
        self.assertTrue(judge(tb, "13.60", dict(ALPHA), ALPHA, set(), allow_builds=frozenset({tb}))["on_base"])
        r = judge(tb, "13.60", dict(ALPHA, EDEN_UP_PS5_FAST_CLOCK="1"), ALPHA, set(), allow_builds=frozenset({tb}))
        self.assertFalse(r["on_base"])

    def test_unknown_build_or_env_fails(self):
        self.assertFalse(judge(None, "12.40", dict(ALPHA), ALPHA, set())["on_base"])
        self.assertFalse(judge(ALPHA_BUILD, "12.40", {}, ALPHA, set())["on_base"])


@unittest.skipUnless(ALPHA_ENV.is_file(), "the package's alpha env isn't on this machine")
class RealRuns(unittest.TestCase):
    def run_tool(self, runs, *extra):
        return subprocess.run([sys.executable, "-I", str(HERE / "base_check.py"), *runs, "--alpha-env", str(ALPHA_ENV),
                               *extra], capture_output=True, text=True)

    def l5s1(self):
        runs = sorted(glob.glob(str(PKG / "sessions/*/runs/runM1L5S1-0[1-4]-*")))
        if not runs:
            self.skipTest("L5S1 runs not on disk")
        return runs

    def arm_map(self, d, lines):
        import json, tempfile
        f = Path(tempfile.mkdtemp()) / "map.json"
        f.write_text(json.dumps({"runM1L5S1-04-A1": lines}))
        return str(f)

    def test_our_l5s_controls_and_arms_pass_with_the_rules_map(self):
        p = self.run_tool(self.l5s1(), "--arm-map", self.arm_map(None, ["EDEN_STREAM_RING_MIB"]))
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)

    def test_an_arm_start_without_the_rules_fails(self):
        # declared.json alone no longer puts a run on the base (review of PR #105)
        p = self.run_tool(self.l5s1())
        self.assertEqual(p.returncode, 1, p.stdout)
        self.assertIn("runM1L5S1-04-A1: OFF BASE", p.stdout)

    def test_a_declared_line_the_rules_do_not_give_fails(self):
        # the rules give A1 another line; its declared.json claims STREAM_RING_MIB
        p = self.run_tool(self.l5s1(), "--arm-map", self.arm_map(None, ["EDEN_GMMU_SPARSE"]))
        self.assertIn("declared.json claims lines the frozen rules don't give this run", p.stdout)


if __name__ == "__main__":
    unittest.main()
