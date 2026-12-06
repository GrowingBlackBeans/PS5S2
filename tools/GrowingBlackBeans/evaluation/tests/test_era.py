"""snapshot_lib.era v2 and cache_group.
python3 -I -m unittest discover -s tools/GrowingBlackBeans/evaluation/tests   (or: python3 -I tests/test_era.py)"""
import pathlib, sys, unittest
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from snapshot_lib import era, cache_group  # noqa: E402

CASES = [
    (dict(s_build_key='01.219.028 (Nov 14 2026 23:24:15)'), 'A'),
    (dict(s_build_key='01.219.028 (Nov 28 2026 13:36:42)'), 'B'),
    (dict(s_build_key='T120'), 'D'), (dict(s_build_key='T186'), 'A'), (dict(s_build_key='T191'), 'B'),
    (dict(s_build_key='{"commit": null, "eboot_sha256_16": null, "tag": null, "version": "01.219.028 (Nov  8 2026 11:12:05)"}'), 'D'),
    (dict(s_build_key='{"commit": null, "eboot_sha256_16": "3a42567cb024434f"}', build='01.219.028 (Nov 10 2026 09:06:51)'), 'D'),
    (dict(s_build_key='', build='01.219.925 (Nov 20 2026 12:33:41)'), 'C'),
    (dict(s_build_key='', build='', path='/x/runs/A/2026-11-09-run1'), 'D'),
    (dict(s_build_key='', build='', path='/x/runPlay9'), 'E'),
]


class Era(unittest.TestCase):
    def test_era_v2(self):
        for row, want in CASES:
            with self.subTest(row=row):
                self.assertEqual(era(row)[0], want)

    def test_cache_group(self):
        self.assertEqual(cache_group(dict(s_cache_class='warm', s_driver_cache_loaded='False')), 'warm store, driver cold')
        self.assertEqual(cache_group(dict(s_cache_class='warm', s_driver_cache_loaded='True')), 'warm')


if __name__ == '__main__':
    unittest.main()
