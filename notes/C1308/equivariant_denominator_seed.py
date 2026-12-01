"""Compare actual-seed denominator ideals with PARI's ideal-power test."""
import argparse
from hashlib import sha256
import json
from pathlib import Path

from sage.all import ZZ, pari
from fricke_seed_product_order import BAD_PRIMES, DEGREE, BASE_DEGREE, canonical_json
from fricke_seed_projected_trace import MarkedTrace
from fricke_seed_trace_ideal import analyze_cubic

HERE = Path(__file__).resolve().parent


def compute():
    pari.allocatemem(100_000_000, 1_000_000_000, silent=True)
    source = (HERE / 'fricke_seed_marked_field.json').read_bytes()
    model = MarkedTrace(json.loads(source))
    nf = pari.nfinit([model.base, BAD_PRIMES])
    vector = [0]*DEGREE
    vector[0] = -41
    vector[BASE_DEGREE] = vector[3*BASE_DEGREE] = 1

    def ideal_denominator(coefficients):
        result = pari.idealhnf(nf, 1)
        for value in coefficients:
            result = pari.idealadd(nf, result, value)
        return pari.idealhnf(nf, pari.idealinv(nf, result))

    def test(row):
        cubic = model.relative_polynomial(row)
        e1, e2, e3 = -cubic.polcoef(2), cubic.polcoef(1), -cubic.polcoef(0)
        ideal = ideal_denominator([e2,e3])
        weighted = ideal_denominator([e1**6,e2**3,e3**2])
        assert weighted == pari.idealpow(nf, ideal, 3)
        square = bool(pari.idealispower(nf, ideal, 2))
        assert square
        # Remove prime ideals above the known bad rational primes via ideal
        # sums, retaining exact integral ideals and avoiding prime factoring.
        outside = ideal
        for p in BAD_PRIMES:
            norm = ZZ(pari.idealnorm(nf, outside))
            exponent = int(norm.valuation(p))
            if exponent:
                part = pari.idealadd(nf, outside, pari(p)**exponent)
                outside = pari.idealdiv(nf, outside, part)
        outside = pari.idealhnf(nf, outside)
        pari_result = bool(pari.idealispower(nf, outside, 7))
        smith = analyze_cubic(model.base, cubic)
        smith_result = smith['denominator_is_seventh_power_outside_s']
        assert pari_result == smith_result
        return {'weighted_equals_ordinary_cubed': True, 'ordinary_ideal_is_square': square,
                'pari_seventh_power_outside_s': pari_result,
                'smith_seventh_power_outside_s': smith_result,
                'ideal_norm_bits': int(ZZ(pari.idealnorm(nf, ideal)).nbits())}

    cases = {'X+Y-41': test(vector), '(X+Y)^7': test(model.mixed_seventh_power())}
    assert not cases['X+Y-41']['pari_seventh_power_outside_s']
    assert cases['(X+Y)^7']['pari_seventh_power_outside_s']
    return {'schema':1, 'marked_field_sha256':sha256(source).hexdigest(), 'cases':cases}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    output = canonical_json(compute()).decode()
    if args.check:
        if output != Path(__file__).with_suffix('.json').read_text():
            raise SystemExit('Seed denominator certificate differs from replay')
        print('Seed denominator certificate verified')
    else:
        print(output, end='')


if __name__ == '__main__':
    main()
