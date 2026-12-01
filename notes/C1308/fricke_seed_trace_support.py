"""Test S-integrality and negative root valuations without integer factorization.

Input is a trusted local JSON array of rational coefficients in ascending order,
including zero coefficients. The polynomial must be nonzero and monic. Output
atoms are pairwise coprime integers outside S occurring in a denominator;
numerator-only factors are reported separately. A positive Newton slope means
a negative root valuation. Zero roots are ignored by the Newton polygon.
"""

import argparse
from fractions import Fraction
from hashlib import sha256
import json
from math import gcd, lcm
from pathlib import Path
import sys

if hasattr(sys, 'set_int_max_str_digits'):
    sys.set_int_max_str_digits(0)

S = (2, 7, 11, 47, 349)


def strip(value):
    value = abs(value)
    for p in S:
        while value and value % p == 0:
            value //= p
    return value


def gcd_free(values):
    atoms = sorted({v for v in values if v > 1})
    while True:
        for i, a in enumerate(atoms):
            for b in atoms[i+1:]:
                d = gcd(a, b)
                if d != 1:
                    atoms = sorted(({*atoms} - {a, b}) | {v for v in (d, a//d, b//d) if v > 1})
                    break
            else:
                continue
            break
        else:
            return atoms


def power_valuation(value, atom):
    exponent = 0
    while value % atom == 0:
        value //= atom
        exponent += 1
    return exponent, value


def denominator_atoms(normalized):
    """Refine denominator atoms only where numerator factors overlap them."""
    atoms = gcd_free([pair[1] for pair in normalized if pair])
    for pair in normalized:
        if pair is None or not atoms:
            continue
        numerator = pair[0]
        shared = []
        for atom in atoms:
            part = gcd(numerator, atom)
            while part > 1:
                shared.append(part)
                numerator //= part
                part = gcd(numerator, atom)
        if shared:
            atoms = gcd_free(atoms + shared)
    return atoms


def exact_power(value, n):
    if n == 1:
        return True
    if n > value.bit_length():
        return False
    low, high = 1, 1 << ((value.bit_length() + n - 1)//n)
    while low <= high:
        middle = (low + high)//2
        power = middle**n
        if power == value:
            return True
        if power < value:
            low = middle + 1
        else:
            high = middle - 1
    return False


def lower_polygon(points):
    hull = []
    for point in points:
        while len(hull) >= 2:
            a, b = hull[-2:]
            if (b[1]-a[1])*(point[0]-b[0]) < (point[1]-b[1])*(b[0]-a[0]):
                break
            hull.pop()
        hull.append(point)
    return [Fraction(b[1]-a[1], b[0]-a[0]) for a, b in zip(hull, hull[1:])]


def analyze(coefficients):
    coefficients = [Fraction(x) for x in coefficients]
    if not coefficients or coefficients[-1] != 1:
        raise ValueError('Input must be a nonzero monic polynomial in ascending order')
    normalized = [None if not c else (strip(c.numerator), strip(c.denominator))
                  for c in coefficients]
    atoms = denominator_atoms(normalized)
    exponents = []
    numerator_remainders = []
    for pair in normalized:
        if pair is None:
            exponents.append(None)
            numerator_remainders.append(None)
            continue
        numerator, denominator = pair
        row = []
        for atom in atoms:
            positive, numerator = power_valuation(numerator, atom)
            negative, denominator = power_valuation(denominator, atom)
            row.append(positive-negative)
        assert denominator == 1 and all(gcd(numerator, atom) == 1 for atom in atoms)
        exponents.append(row)
        numerator_remainders.append(str(numerator))
    results = []
    for i, atom in enumerate(atoms):
        points = [(j, row[i]) for j, row in enumerate(exponents) if row is not None]
        slopes = [s for s in lower_polygon(points) if s > 0]
        required = 1
        for slope in slopes:
            required = lcm(required, 7*slope.denominator // gcd(slope.numerator, 7*slope.denominator))
        results.append({'atom': atom, 'positive_slopes': [str(s) for s in slopes],
                        'required_power': required, 'passes': exact_power(atom, required)})
    return {'s_primes': list(S), 'coefficients': [str(c) for c in coefficients],
            'atoms': results, 'coefficient_exponents': exponents,
            'numerator_only_remainders': numerator_remainders,
            's_integral': all(pair is None or pair[1] == 1 for pair in normalized),
            'negative_root_valuations_divisible_by_seven': all(r['passes'] for r in results)}


def trial_factors(n):
    factors = {}
    p = 2
    while p*p <= n:
        while n % p == 0:
            factors[p] = factors.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        factors[n] = factors.get(n, 0) + 1
    return factors


def factored_reference(coefficients):
    coefficients = [Fraction(x) for x in coefficients]
    primes = set()
    for c in coefficients:
        if c:
            primes.update(trial_factors(abs(c.numerator)))
            primes.update(trial_factors(c.denominator))
    primes.difference_update(S)
    integral, roots = True, True
    for p in sorted(primes):
        points = []
        for i, c in enumerate(coefficients):
            if c:
                numerator = trial_factors(abs(c.numerator)).get(p, 0)
                denominator = trial_factors(c.denominator).get(p, 0)
                integral &= denominator == 0
                points.append((i, numerator-denominator))
        # Gift-wrap the polygon independently of the stack implementation.
        slopes = []
        start = 0
        while start < len(points)-1:
            x0, y0 = points[start]
            candidates = [(Fraction(y-y0, x-x0), j)
                          for j, (x, y) in enumerate(points[start+1:], start+1)]
            slope = min(item[0] for item in candidates)
            start = max(j for candidate, j in candidates if candidate == slope)
            slopes.append(slope)
        for slope in slopes:
            if slope > 0:
                roots &= slope.denominator == 1 and slope.numerator % 7 == 0
    return bool(integral), bool(roots)


def tests():
    examples = [
        ['1', '1'], ['0', '1'], ['0', '0', '1'],
        ['1/2187', '0', '1'],  # Seventh-power denominator, half-integral root valuations.
        ['1/4782969', '0', '1'],  # Both root valuations are negative seven.
        ['1/823543', '0', '1'],  # Seven belongs to S.
        ['1/3', '1/9', '1'],
        ['1/3', '1/9', '1/27', '1'],
        ['1/27', '1/9', '1/3', '1'],
        ['1/108', '1/18', '1'],
        ['1/36', '1/9', '1/25', '1'],
        ['1/3', '0', '1/5', '0', '1'],
        ['9', '0', '3', '1'],
        ['1/2401', '0', '1/128', '1'],
    ]
    rows = []
    for values in examples:
        result = analyze(values)
        reference = factored_reference(values)
        got = (result['s_integral'], result['negative_root_valuations_divisible_by_seven'])
        assert got == reference, (values, got, reference)
        rows.append({'coefficients': values, 's_integral': got[0], 'root_condition': got[1],
                     'atoms': result['atoms']})
    assert not rows[3]['root_condition'] and rows[4]['root_condition']
    return {'schema': 1, 'reference': 'independent trial prime factorization', 'tests': rows}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('polynomial', type=Path, nargs='?', help='JSON coefficient array, ascending')
    parser.add_argument('--check', action='store_true', help='replay the small factored-reference tests')
    args = parser.parse_args()
    if args.polynomial and args.check:
        parser.error('choose a polynomial or --check')
    result = analyze(json.loads(args.polynomial.read_text())) if args.polynomial else tests()
    output = json.dumps(result, sort_keys=True, separators=(',', ':')) + '\n'
    if args.check:
        if output != Path(__file__).with_suffix('.json').read_text():
            raise SystemExit('Trace-support certificate differs from replay')
        print('Trace-support certificate verified')
    else:
        print(output, end='')


if __name__ == '__main__':
    main()
