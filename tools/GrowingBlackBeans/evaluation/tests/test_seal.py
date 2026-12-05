"""seal.py round trip with a throwaway key (no passphrase); needs openssl.
python3 -I -m unittest discover -s tools/GrowingBlackBeans/evaluation/tests   (or: python3 -I tests/test_seal.py)"""
import pathlib, shutil, subprocess, sys, tempfile, unittest
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import seal  # noqa: E402


@unittest.skipUnless(shutil.which('openssl'), 'openssl not found')
class SealRoundTrip(unittest.TestCase):
    def setUp(self):
        self.saved = seal.EV, seal.PUB, seal.PRIV, seal.SEALS

    def tearDown(self):
        seal.EV, seal.PUB, seal.PRIV, seal.SEALS = self.saved

    def test_seal_unseal(self):
        with tempfile.TemporaryDirectory() as td:
            td = pathlib.Path(td); (td / 'sealed').mkdir()
            seal.EV, seal.PUB, seal.PRIV, seal.SEALS = td, td / 'sealed/seal-public.pem', td / 'priv.pem', td / 'sealed/SEALS.md'
            subprocess.run(['openssl', 'genpkey', '-algorithm', 'RSA', '-pkeyopt', 'rsa_keygen_bits:2048', '-out', str(seal.PRIV)], check=True, capture_output=True)
            subprocess.run(['openssl', 'pkey', '-in', str(seal.PRIV), '-pubout', '-out', str(seal.PUB)], check=True, capture_output=True)
            rep = td / 'staging'; rep.mkdir(); (rep / 'REPORT.md').write_text('# a sealed conclusion\n')
            seal.seal('t', rep)
            self.assertFalse(rep.exists())
            self.assertNotIn(b'sealed conclusion', (td / 'sealed/t/report.tar.gz.enc').read_bytes())
            seal.unseal('t')
            self.assertEqual((td / 'sealed/t/opened/t/REPORT.md').read_text(), '# a sealed conclusion\n')


if __name__ == '__main__':
    unittest.main()
