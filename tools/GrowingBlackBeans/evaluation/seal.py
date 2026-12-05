"""Seal and unseal the holistic report of an evaluation cycle (4 Dec 2026).

The sealed report is encrypted to a public key whose private half only the key holder has (passphrase-protected,
in GHB_SEAL_DIR, never shared and never in the evaluation folder). Anyone can seal; only the key holder can open. The
analyst who seals never sees the plaintext again, and the seal record (sha256 of the plaintext archive) shows after
opening that nothing changed. Each person who runs the pipeline makes their own key; keys are never passed around.

    python3 -I seal.py make-key                 the KEY HOLDER runs this once, in a terminal: asks for a passphrase twice
    python3 -I seal.py seal CYCLE FOLDER        archive FOLDER, encrypt it, delete the plaintext, record it in SEALS.md
    python3 -I seal.py unseal CYCLE             the KEY HOLDER runs this: asks for the passphrase; writes sealed/CYCLE/opened/
    python3 -I seal.py verify CYCLE             after unsealing: the opened archive matches the recorded sha256

Where things are (evalconfig.py): sealed/ under EVAL_DIR; the private key in GHB_SEAL_DIR (default ~/.ghb-seal).
"""
import datetime, hashlib, os, pathlib, shutil, subprocess, sys, tarfile, tempfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import evalconfig  # noqa: E402

EV = evalconfig.EVAL_DIR
PUB = EV / 'sealed/seal-public.pem'
PRIV = evalconfig.SEAL_DIR / 'seal-private.pem'
SEALS = EV / 'sealed/SEALS.md'


def sha(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()


def run(*a, **k):
    r = subprocess.run(list(a), **k)
    if r.returncode: sys.exit(f'failed: {" ".join(a[:3])}')
    return r


def make_key():
    if PRIV.exists(): sys.exit(f'{PRIV} exists already; delete it yourself to start over')
    PRIV.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    PUB.parent.mkdir(parents=True, exist_ok=True)
    print('Choose a passphrase. Only you will know it; without it the sealed reports cannot be opened.')
    run('openssl', 'genpkey', '-algorithm', 'RSA', '-pkeyopt', 'rsa_keygen_bits:3072', '-aes256', '-out', str(PRIV))
    os.chmod(PRIV, 0o600)
    print('Type the passphrase once more to write the public half:')
    run('openssl', 'pkey', '-in', str(PRIV), '-pubout', '-out', str(PUB))
    print(f'private: {PRIV} (yours; never shared, never in the evaluation folder)\npublic:  {PUB}')


def seal(cycle, folder):
    folder = pathlib.Path(folder).resolve()
    if not PUB.exists(): sys.exit('no public key yet: the key holder runs `seal.py make-key` first')
    out = EV / 'sealed' / cycle
    if (out / 'report.tar.gz.enc').exists(): sys.exit(f'{cycle} is sealed already')
    out.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as td:
        tar = pathlib.Path(td) / 'report.tar.gz'
        with tarfile.open(tar, 'w:gz') as tf: tf.add(folder, arcname=cycle)
        plain = sha(tar)
        key = pathlib.Path(td) / 'k.txt'
        key.write_text(subprocess.run(['openssl', 'rand', '-hex', '32'], capture_output=True, text=True).stdout.strip() + '\n')
        run('openssl', 'enc', '-aes-256-cbc', '-pbkdf2', '-salt', '-in', str(tar), '-out', str(out / 'report.tar.gz.enc'), '-pass', f'file:{key}')
        run('openssl', 'pkeyutl', '-encrypt', '-pubin', '-inkey', str(PUB), '-pkeyopt', 'rsa_padding_mode:oaep', '-in', str(key), '-out', str(out / 'key.enc'))
    shutil.rmtree(folder)
    line = (f'| {cycle} | {datetime.datetime.now().isoformat(timespec="seconds")} | `{plain[:16]}` | '
            f'`{sha(out / "report.tar.gz.enc")[:16]}` | sealed, not opened |\n')
    if not SEALS.exists():
        SEALS.write_text('# Seals\n\n| Cycle | Sealed at | sha256 of the plaintext archive | sha256 of the sealed file | State |\n|---|---|---|---|---|\n')
    with open(SEALS, 'a') as f: f.write(line)
    (out / 'plaintext.sha256').write_text(plain + '\n')
    print(f'sealed {cycle}: plaintext sha256 {plain[:16]}; the plaintext folder is deleted')


def unseal(cycle):
    out = EV / 'sealed' / cycle
    with tempfile.TemporaryDirectory() as td:
        key = pathlib.Path(td) / 'k.txt'
        print('Your passphrase:')
        run('openssl', 'pkeyutl', '-decrypt', '-inkey', str(PRIV), '-pkeyopt', 'rsa_padding_mode:oaep', '-in', str(out / 'key.enc'), '-out', str(key))
        tar = out / 'opened.tar.gz'
        run('openssl', 'enc', '-d', '-aes-256-cbc', '-pbkdf2', '-in', str(out / 'report.tar.gz.enc'), '-out', str(tar), '-pass', f'file:{key}')
    verify(cycle)
    with tarfile.open(tar) as tf: tf.extractall(out / 'opened')
    print(f'opened into {out / "opened"}')


def verify(cycle):
    out = EV / 'sealed' / cycle
    ok = sha(out / 'opened.tar.gz') == (out / 'plaintext.sha256').read_text().strip()
    print('the opened report matches its seal' if ok else 'MISMATCH: the opened archive is not what was sealed')
    if not ok: sys.exit(1)


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else ''
    if cmd == 'make-key': make_key()
    elif cmd == 'seal': seal(sys.argv[2], sys.argv[3])
    elif cmd == 'unseal': unseal(sys.argv[2])
    elif cmd == 'verify': verify(sys.argv[2])
    else: print(__doc__)
