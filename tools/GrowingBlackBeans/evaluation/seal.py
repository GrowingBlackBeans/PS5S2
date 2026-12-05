"""Seal and unseal the holistic report of an evaluation cycle (4 Dec 2026).

The sealed report is encrypted to a public key whose private half only the key holder has (passphrase-protected,
in GHB_SEAL_DIR, never shared and never in the evaluation folder). Anyone can seal; only the key holder can open. The
analyst who seals never sees the plaintext again. Each person who runs the pipeline makes their own key; keys are never
passed around.

What shows that nothing changed after sealing (review of #67): not the hash files next to the sealed file (anyone who
can write EVAL_DIR could re-seal both), but two values kept outside EVAL_DIR. The public key's fingerprint goes into
CYCLES.md when the key is made; the sealer passes it to `seal --key-fp` (a swapped key is refused) and reports the
plaintext hash seal prints in its final reply. `unseal` and `verify` take that reported hash (`--expect`) and the
fingerprint, and pass only when the opened archive and the key match both.

    python3 -I seal.py make-key                       the KEY HOLDER, once, in a terminal: a passphrase twice; prints the fingerprint
    python3 -I seal.py seal CYCLE STAGING --key-fp FP  STAGING must be EVAL_DIR/sealed/CYCLE/staging; encrypts it, deletes it
    python3 -I seal.py unseal CYCLE --expect HASH --key-fp FP   the KEY HOLDER: asks for the passphrase; writes sealed/CYCLE/opened/
    python3 -I seal.py verify CYCLE --expect HASH --key-fp FP   after unsealing: the opened archive and the key match the reported values
    python3 -I seal.py fingerprint                    the public key's fingerprint
CYCLE: letters, digits, '-', '_' and '.', not starting with '.'. HASH: the reported prefix, 16 hex digits or more.

Where things are (evalconfig.py): sealed/ under EVAL_DIR; the private key in GHB_SEAL_DIR (default ~/.ghb-seal).
"""
import datetime, hashlib, os, pathlib, re, shutil, subprocess, sys, tarfile, tempfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import evalconfig  # noqa: E402

EV = evalconfig.eval_dir()   # refused inside the GHB clone
PUB = EV / 'sealed/seal-public.pem'
PRIV = evalconfig.SEAL_DIR / 'seal-private.pem'
SEALS = EV / 'sealed/SEALS.md'


def sha(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()


def fingerprint():
    """sha256 of the public key (DER), first 16 hex digits."""
    der = subprocess.run(['openssl', 'pkey', '-pubin', '-in', str(PUB), '-outform', 'DER'], capture_output=True)
    if der.returncode: sys.exit(f'cannot read the public key {PUB}')
    return hashlib.sha256(der.stdout).hexdigest()[:16]


def check_cycle(cycle):
    if not re.fullmatch(r'[A-Za-z0-9_-][A-Za-z0-9._-]*', cycle) or '..' in cycle:
        sys.exit(f'bad cycle name {cycle!r}: letters, digits, "-", "_" and "." only, not starting with "."')
    return cycle


def check_fp(fp):
    if not fp: sys.exit('pass --key-fp: the key fingerprint recorded in CYCLES.md (seal.py fingerprint prints this key\'s)')
    have = fingerprint()
    if not have.startswith(fp.lower()) or len(fp) < 16:
        sys.exit(f'the public key in {PUB.parent} has fingerprint {have}, not {fp}: refusing')


def opt(name):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv[:-1] else None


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
    print(f'fingerprint: {fingerprint()}  (record it in CYCLES.md; sealers pass it as --key-fp)')


def seal(cycle, folder, key_fp=None):
    check_cycle(cycle)
    out = EV / 'sealed' / cycle
    # review of #67: a symlinked staging folder would resolve to its target on both sides of the check below
    if pathlib.Path(folder).is_symlink() or (out / 'staging').is_symlink() or out.is_symlink():
        sys.exit(f'refusing: {out / "staging"} or the folder given is a symlink')
    folder = pathlib.Path(folder).resolve()
    # review of #67: seal deletes the folder, so only the cycle's own staging folder is accepted
    if folder != (out / 'staging').resolve() or not folder.is_dir():
        sys.exit(f'refusing: seal only takes {out / "staging"} (got {folder})')
    if not PUB.exists(): sys.exit('no public key yet: the key holder runs `seal.py make-key` first')
    check_fp(key_fp)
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
    fp = fingerprint()
    line = (f'| {cycle} | {datetime.datetime.now().isoformat(timespec="seconds")} | `{plain[:16]}` | '
            f'`{sha(out / "report.tar.gz.enc")[:16]}` | `{fp}` | sealed, not opened |\n')
    if not SEALS.exists():
        SEALS.write_text('# Seals\n\n| Cycle | Sealed at | sha256 of the plaintext archive | sha256 of the sealed file | key | State |\n|---|---|---|---|---|---|\n')
    with open(SEALS, 'a') as f: f.write(line)
    (out / 'plaintext.sha256').write_text(plain + '\n')
    print(f'sealed {cycle}: plaintext sha256 {plain[:16]}, key {fp}; the plaintext folder is deleted (report both values)')


def unseal(cycle, expect=None, key_fp=None):
    check_cycle(cycle)
    if not expect: sys.exit('pass --expect: the plaintext hash the sealer reported (CYCLES.md)')
    out = EV / 'sealed' / cycle
    with tempfile.TemporaryDirectory() as td:
        key = pathlib.Path(td) / 'k.txt'
        print('Your passphrase:')
        run('openssl', 'pkeyutl', '-decrypt', '-inkey', str(PRIV), '-pkeyopt', 'rsa_padding_mode:oaep', '-in', str(out / 'key.enc'), '-out', str(key))
        tar = out / 'opened.tar.gz'
        run('openssl', 'enc', '-d', '-aes-256-cbc', '-pbkdf2', '-in', str(out / 'report.tar.gz.enc'), '-out', str(tar), '-pass', f'file:{key}')
    verify(cycle, expect, key_fp)
    with tarfile.open(tar) as tf:
        if hasattr(tarfile, 'data_filter'): tf.extractall(out / 'opened', filter='data')
        else: tf.extractall(out / 'opened')
    print(f'opened into {out / "opened"}')


def verify(cycle, expect=None, key_fp=None):
    """Passes only when the opened archive's sha256 starts with the hash the sealer reported (kept outside EVAL_DIR)
    and the public key is the one recorded. plaintext.sha256, next to the sealed file, is shown but proves nothing."""
    check_cycle(cycle)
    if not expect or len(expect) < 16 or not re.fullmatch(r'[0-9a-fA-F]+', expect):
        sys.exit('pass --expect with the plaintext hash the sealer reported (16 hex digits or more, from CYCLES.md)')
    check_fp(key_fp)
    out = EV / 'sealed' / cycle
    got = sha(out / 'opened.tar.gz')
    ok = got.startswith(expect.lower())
    local = out / 'plaintext.sha256'
    if local.exists() and local.read_text().strip() != got:
        print('note: plaintext.sha256 next to the sealed file differs from the opened archive')
    print(f'the opened report matches the reported hash {expect} and key {key_fp}' if ok
          else f'MISMATCH: the opened archive is {got[:16]}, not the reported {expect}')
    if not ok: sys.exit(1)


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else ''
    if cmd == 'make-key': make_key()
    elif cmd == 'seal': seal(sys.argv[2], sys.argv[3], opt('--key-fp'))
    elif cmd == 'unseal': unseal(sys.argv[2], opt('--expect'), opt('--key-fp'))
    elif cmd == 'verify': verify(sys.argv[2], opt('--expect'), opt('--key-fp'))
    elif cmd == 'fingerprint': print(fingerprint())
    else: print(__doc__)
