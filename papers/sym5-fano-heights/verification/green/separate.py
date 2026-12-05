"""Check a finite-box separation for the absolute value of the AA cusp constant."""
from fractions import Fraction
from flint import arb, ctx, fmpz_mat, fmpq_mat

ctx.dps = 230
EXPONENT_BOUND = 2**184
CANDIDATE = 537477120
SIDE = EXPONENT_BOUND + CANDIDATE


def separate(primes, scale_digits, cusp_digits):
    scale = 10**scale_digits
    rounded = []
    for p in primes:
        real = arb(p).log() * scale
        integer = int((real + arb(1) / 2).floor().unique_fmpz())
        assert (real - integer).abs_upper() < arb(1) / 2
        rounded.append(integer)
    n = len(primes)
    original = fmpz_mat([[int(i == j) for j in range(n)] + [rounded[i]] for i in range(n)])
    reduced, transform = original.lll(transform=True)
    assert abs(transform.det()) == 1 and transform * original == reduced
    basis = fmpq_mat(reduced)
    dual = basis.transpose() * (basis * basis.transpose()).inv()
    assert basis * dual == fmpq_mat([[int(i == j) for j in range(n)] for i in range(n)])
    # Each difference of exponents is bounded by SIDE. Rounding each
    # logarithm costs <1/2 per unit exponent. A cusp error costs 7680
    # times as much in log(c); round the implied last coordinate up.
    log_error = Fraction(7680, 10**cusp_digits)
    weights = [SIDE] * n + [int(n * Fraction(SIDE, 2) + scale * log_error) + 1]
    bounds = []
    for i in range(n):
        upper = sum(w * abs(Fraction(str(dual[j, i]))) for j, w in enumerate(weights))
        assert 2 * upper < 1
        bounds.append(upper)
    print('primes', primes, 'log scale', scale_digits, 'admissible cusp discrepancy 10^-', cusp_digits)
    print('signed exponent difference bound', SIDE)
    print('integer logarithms', rounded)
    print('unimodular transformation', transform.tolist())
    print('exact upper bounds on absolute integer coordinates')
    for bound in bounds:
        print(bound)


if __name__ == '__main__':
    separate((2, 3, 5), 174, 124)
    separate((3, 5), 119, 65)
