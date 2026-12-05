"""Combine the certified Stage B Green enclosures in the C1339 frames."""
from pathlib import Path
import subprocess
import sys
import re

from flint import arb, ctx

ctx.dps = 90
CARD = Path(__file__).resolve().parents[1]
CANONICAL = CARD / 'stage-b-diagonal-balls/certificate.txt'
MIXED = CARD / 'stage-b-periods/chen-certified.txt'
RECOGNIZER = CARD.parent / 'C1339/stage4d-recognition/recognize.py'


def read_ball(path, label):
    for line in path.read_text().splitlines():
        if line.startswith(label):
            return arb(line[len(label):].strip())
    raise ValueError(f'Missing {label} in {path.name}')


def decimal_endpoint(integer, power):
    """No conversion through a binary float."""
    whole, frac = divmod(integer, 10**power)
    return f'{whole}.{frac:0{power}d}'


def main():
    cusp = CARD / 'stage-b-cusp-anchor/direct-ball-certificate.txt'
    checked = re.search(r'absolute upper (.+)', cusp.read_text())
    if not checked or not arb(checked[1]).abs_upper() < arb('1e-124'):
        raise ValueError('Cusp certificate did not isolate the anchor exponent.')
    aa = read_ball(cusp, 'AA at 7 ')
    bb = read_ball(cusp, 'BB at 7 ')
    high_mixed = CARD / 'stage-b-mixed-precision/certificate.txt'
    ab = read_ball(high_mixed, 'Canonical mixed value at u=7:')
    assert aa.overlaps(read_ball(CANONICAL, 'Canonical AA at u=7:'))
    assert bb.overlaps(read_ball(CANONICAL, 'Canonical BB at u=7:'))
    assert ab.overlaps(read_ball(MIXED, 'Canonical mixed value:'))
    assert 2 * 537477120 == 243 * 4423680
    assert 32 * 3840 * 144 == 16 * 1105920
    denominator = 7680
    log3 = arb(3).log()
    log11 = arb(11).log()
    ab += 1105920 * log11 / denominator
    bb += (4423680 * log3 - 2678784 * log11) / denominator
    bb_total = bb + arb(496) * log11 / 45
    determinant = aa * bb_total - ab**2
    assert aa < 0 and bb_total < 0 and determinant > 0
    for label, value in [('AA infinity and total', aa), ('AB infinity and total', ab),
                         ('BB infinity', bb), ('BB total', bb_total),
                         ('absolute height determinant', determinant)]:
        print(label, value.str(60))
    power = 12
    scale = 10**power
    lo = int((determinant.lower() * scale).floor().unique_fmpz())
    hi = int((determinant.upper() * scale).ceil().unique_fmpz())
    low, high = decimal_endpoint(lo, power), decimal_endpoint(hi, power)
    assert arb(low) < determinant and arb(high) > determinant
    print('outward decimal regulator bounds', low, high)
    for height in (10, 100, 1000):
        command = [sys.executable, str(RECOGNIZER), '--reg', low, high,
                   '--kappa', '11.7780045106', '11.7780053908', '--height', str(height)]
        result = subprocess.run(command, check=True, capture_output=True, text=True)
        print(f'C1339 preregistered height {height}')
        print(result.stdout.rstrip())
        expected = 'HIT' if height == 1000 else 'MISS'
        assert result.stdout.split()[0] == expected
        if height == 1000:
            assert 'intersecting_bands=1' in result.stdout
            assert 'representative_q=1/10903552 ' in result.stdout
    center = arb(1) / 10903552
    assert 2**13 * 11**3 == 10903552
    print('R times recognized center', (determinant * center).str(58))
    reference = arb('11.77800487273092113792998774925')
    print('relative discrepancy against higher-precision numerical kappa',
          (reference / (determinant * center) - 1).abs_upper().str(12))


if __name__ == '__main__':
    main()
