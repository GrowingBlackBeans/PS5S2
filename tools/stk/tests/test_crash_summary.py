"""runfolder.crash_files finds a packed crash-summary.txt as well as crash-YYYYMMDD-HHMMSS.txt (4 Dec 2026)."""
import pathlib, sys, tempfile, unittest
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from runfolder import RunFolder  # noqa: E402

REPORT = ("EglantinePS5 crash report\nversion: 01.219.028 (code size 0x2c31720)\n"
          "time: 2026-11-12 21:02:17, 100 s after the app started\nreason: std::bad_alloc\nthread: GPUBack (0x1)\n")


class CrashSummary(unittest.TestCase):
    def check(self, name):
        with tempfile.TemporaryDirectory() as d:
            p = pathlib.Path(d)
            (p / 'eden_log.txt').write_text('[  99.000000] Frontend <Info> x: started\n')
            (p / 'stderr.log').write_text('')
            (p / name).write_text(REPORT)
            mine, _ = RunFolder(p).crash_files()
            return [m.name for m in mine]

    def test_packed_summary(self):
        self.assertEqual(self.check('crash-summary.txt'), ['crash-summary.txt'])

    def test_console_name(self):
        self.assertEqual(self.check('crash-20261112-210217.txt'), ['crash-20261112-210217.txt'])

    def test_other_names_ignored(self):
        self.assertEqual(self.check('crash-index.txt'), [])


if __name__ == '__main__':
    unittest.main()
