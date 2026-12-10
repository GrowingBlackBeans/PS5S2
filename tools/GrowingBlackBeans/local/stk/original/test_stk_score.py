#!/usr/bin/env python3
"""Tests for stk_score.py against real saved baseline runs and synthetic edge cases."""
import json
import tempfile
import unittest
from pathlib import Path

from stk_score import score_run

RUN_940_KOKIRI = Path(
    "~/antigravity/eglantineps5-build-artifacts/runs-9.40/"
    "20261115T193408Z-a186keep-alpha-settings-kokiri"
)
RUN_1360_KOKIRI = Path(
    "~/antigravity/eglantineps5-build-artifacts/runs-13.60/"
    "20261115T193408Z-a186keep-alpha-settings-kokiri"
)
RUN_1360_FIELD_01 = Path(
    "~/antigravity/eglantineps5-build-artifacts/tracks/13.60-control/runs/01-stock-v40"
)
RUN_1360_FIELD_02 = Path(
    "~/antigravity/eglantineps5-build-artifacts/tracks/13.60-control/runs/02-stock-v40"
)


class TestStkScore(unittest.TestCase):
    def test_940_kokiri_stock_baseline(self):
        row = score_run(RUN_940_KOKIRI)
        self.assertEqual(row["firmware"], "9.40")
        self.assertEqual(row["build"], "build_84762213")
        self.assertEqual(row["settings_profile"], "stock_alpha_v40")
        self.assertEqual(row["cache_state"], "warm_reused")
        self.assertEqual(row["survival_result"], "completed")
        self.assertEqual(row["crash_class"], "none")
        self.assertIsNotNone(row["fps_mean"])
        self.assertIsNotNone(row["fps_median"])
        self.assertIsNotNone(row["fps_p10"])
        self.assertIsNotNone(row["worst_frame_ms"])
        # Missing vs zero: uninstrumented metrics must be None, not 0
        self.assertIsNone(row["hitch_ms_per_min"])
        self.assertIsNone(row["flashes_per_min"])
        self.assertIsNone(row["game_speed"])
        self.assertIn("missing_", row["hitch_source"])
        self.assertIn("missing_", row["flashes_source"])
        self.assertIn("missing_", row["game_speed_source"])

    def test_1360_kokiri_stock_baseline(self):
        row = score_run(RUN_1360_KOKIRI)
        self.assertEqual(row["firmware"], "13.60")
        self.assertEqual(row["build"], "build_84762213")
        self.assertEqual(row["settings_profile"], "stock_alpha_v40_13x")
        self.assertEqual(row["survival_result"], "completed")
        self.assertIsNotNone(row["largest_free_block_min_mib"])
        self.assertTrue(row["largest_free_block_source"].startswith("stderr."))

    def test_1360_field_crash_baseline(self):
        row = score_run(RUN_1360_FIELD_02)
        self.assertEqual(row["firmware"], "13.60")
        self.assertEqual(row["settings_profile"], "stock_alpha_v40_13x")
        self.assertEqual(row["survival_result"], "crashed")
        self.assertEqual(row["crash_class"], "std::bad_alloc")
        self.assertEqual(row["largest_free_block_min_mib"], 0)
        self.assertIn("resolution 1x", row["mode_resolution"])

    def test_missing_vs_zero_and_fallback_readers(self):
        with tempfile.TemporaryDirectory() as td:
            d = Path(td)
            # Only RADV_PS5_MEMORY present, no eden_log.txt -> fps/shader_builds must be None
            (d / "stderr.log").write_text(
                "RADV_PS5_MEMORY t_s=12.0 pool_mib=12352 available_mib=42\n"
            )
            row = score_run(d)
            self.assertIsNone(row["fps_mean"])
            self.assertIsNone(row["fps_median"])
            self.assertIsNone(row["shader_builds_in_play"])
            self.assertEqual(row["largest_free_block_min_mib"], 42)
            self.assertEqual(row["largest_free_block_source"], "stderr.RADV_PS5_MEMORY_min")
            # JSON serializable
            json.dumps(row)


if __name__ == "__main__":
    unittest.main()
