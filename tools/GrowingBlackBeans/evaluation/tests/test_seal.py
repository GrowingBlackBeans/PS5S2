"""seal.py round trip with a throwaway key (no passphrase), and its refusals; needs openssl.
python3 -I -m unittest discover -s tools/GrowingBlackBeans/evaluation/tests   (or: python3 -I tests/test_seal.py)"""
import pathlib, shutil, subprocess, sys, tempfile, unittest
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import seal  # noqa: E402


def key(path):
    subprocess.run(['openssl', 'genpkey', '-algorithm', 'RSA', '-pkeyopt', 'rsa_keygen_bits:2048', '-out', str(path)], check=True, capture_output=True)


@unittest.skipUnless(shutil.which('openssl'), 'openssl not found')
class Seal(unittest.TestCase):
    def setUp(self):
        self.saved = seal.EV, seal.PUB, seal.PRIV, seal.SEALS
        self.td = tempfile.TemporaryDirectory(); td = pathlib.Path(self.td.name).resolve(); self.ev = td
        (td / 'sealed').mkdir()
        seal.EV, seal.PUB, seal.PRIV, seal.SEALS = td, td / 'sealed/seal-public.pem', td / 'priv.pem', td / 'sealed/SEALS.md'
        key(seal.PRIV)
        subprocess.run(['openssl', 'pkey', '-in', str(seal.PRIV), '-pubout', '-out', str(seal.PUB)], check=True, capture_output=True)
        self.fp = seal.fingerprint()

    def tearDown(self):
        seal.EV, seal.PUB, seal.PRIV, seal.SEALS = self.saved
        self.td.cleanup()

    def staging(self, cycle='t'):
        rep = self.ev / 'sealed' / cycle / 'staging'; rep.mkdir(parents=True); (rep / 'REPORT.md').write_text('# a sealed conclusion\n')
        return rep

    def sealed_hash(self):
        return (self.ev / 'sealed/t/plaintext.sha256').read_text().strip()[:16]

    def test_seal_unseal(self):
        rep = self.staging()
        seal.seal('t', rep, self.fp)
        self.assertFalse(rep.exists())
        self.assertNotIn(b'sealed conclusion', (self.ev / 'sealed/t/report.tar.gz.enc').read_bytes())
        self.assertIn(self.fp, seal.SEALS.read_text())
        seal.unseal('t', self.sealed_hash(), self.fp)
        self.assertEqual((self.ev / 'sealed/t/opened/t/REPORT.md').read_text(), '# a sealed conclusion\n')

    def test_seal_refuses_any_folder_but_the_staging_folder(self):
        # review of #67: `seal c2 .` from the clone root would have encrypted and deleted the checkout
        other = self.ev / 'checkout'; other.mkdir(); (other / 'keep.txt').write_text('x')
        with self.assertRaises(SystemExit): seal.seal('t', other, self.fp)
        self.assertTrue((other / 'keep.txt').exists())
        self.staging()
        with self.assertRaises(SystemExit): seal.seal('t', self.ev / 'sealed', self.fp)

    def test_symlinked_staging_refused(self):
        # review of #67: rmtree would have deleted whatever the link points to
        target = self.ev / 'elsewhere'; target.mkdir(); (target / 'keep.txt').write_text('x')
        (self.ev / 'sealed/t').mkdir(parents=True); (self.ev / 'sealed/t/staging').symlink_to(target)
        with self.assertRaises(SystemExit): seal.seal('t', self.ev / 'sealed/t/staging', self.fp)
        with self.assertRaises(SystemExit): seal.seal('t', target, self.fp)
        self.assertTrue((target / 'keep.txt').exists())

    def test_cycle_name_cannot_escape_sealed(self):
        for bad in ('../x', '..', '.hidden', 'a/b', ''):
            with self.assertRaises(SystemExit): seal.check_cycle(bad)
        self.assertEqual(seal.check_cycle('cycle-2'), 'cycle-2')

    def test_swapped_key_refused(self):
        rep = self.staging()
        with self.assertRaises(SystemExit): seal.seal('t', rep, None)            # no fingerprint given
        with self.assertRaises(SystemExit): seal.seal('t', rep, '0' * 16)        # not the recorded key
        self.assertTrue(rep.exists())

    def test_verify_needs_the_reported_hash(self):
        # review of #67: plaintext.sha256 sits next to the sealed file and can be re-sealed; verify checks the reported hash
        seal.seal('t', self.staging(), self.fp)
        good = self.sealed_hash()
        with self.assertRaises(SystemExit): seal.unseal('t', None, self.fp)
        seal.unseal('t', good, self.fp)
        with self.assertRaises(SystemExit): seal.verify('t', 'f' * 16, self.fp)
        (self.ev / 'sealed/t/plaintext.sha256').write_text('0' * 64 + '\n')        # a rewritten local record doesn't matter
        seal.verify('t', good, self.fp)


if __name__ == '__main__':
    unittest.main()
