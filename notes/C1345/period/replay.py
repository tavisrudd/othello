"""Replay both fixed-point precision controls without altering the artifacts."""
import hashlib
import json
from fractions import Fraction
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
for line in (HERE / 'SHA256SUMS').read_text().splitlines():
    digest, name = line.split('  ', 1)
    assert hashlib.sha256((HERE / name).read_bytes()).hexdigest() == digest, name
certs = []
for digits in (70, 110):
    expected = (HERE / f'period-{digits}.json').read_bytes()
    actual = subprocess.check_output([sys.executable, str(HERE / 'period.py'), str(digits)])
    assert actual == expected, f'{digits}-digit replay changed'
    certs.append(json.loads(actual))
for name in certs[0]['intervals']:
    lo, hi = map(Fraction, certs[0]['intervals'][name])
    tight_lo, tight_hi = map(Fraction, certs[1]['intervals'][name])
    assert lo <= tight_lo <= tight_hi <= hi, name
    if name == 'Omega':
        assert (hi-lo)*10**40 < hi+lo
        assert (tight_hi-tight_lo)*10**40 < tight_hi+tight_lo
print('SHA-256 verified; 70- and 110-digit outputs replay exactly; all intervals nest; both Omega relative radii < 1e-40.')
