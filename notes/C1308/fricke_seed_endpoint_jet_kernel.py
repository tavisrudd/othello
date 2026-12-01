"""Check the paired cusp conditions for weight-two differentials on X_0(94)."""

import argparse
import json
from pathlib import Path

from sage.all import GF, QQ, Gamma0, ModularSymbols, identity_matrix, matrix, pari

LEVEL = 94
PRIME = 349


def compute():
    group = Gamma0(LEVEL)
    space = pari.mfinit([LEVEL, 2], 1)
    operator = pari.mfatkininit(space, 2)
    assert operator[2] == 1
    precision = int(group.sturm_bound(2)) + 1
    basis = list(pari.mfbasis(space))

    def coefficients(forms):
        return matrix(QQ, [list(f.mfcoefs(precision)) for f in forms])[:, 1:]

    original = coefficients(basis)
    transformed = coefficients([pari.mfatkin(operator, f) for f in basis])
    pivots = list(original.pivots())
    genus = int(group.genus())
    assert genus == len(basis) == 11 and pivots == list(range(genus))
    minor = original.matrix_from_columns(pivots)
    assert minor.det().valuation(PRIME) == 0
    normalize = minor.inverse()
    series = normalize * original
    transported = normalize * transformed
    action = transported.matrix_from_columns(pivots)
    assert action * series == transported and action**2 == identity_matrix(genus)
    assert all(den % PRIME for den in [series.denominator(), action.denominator()])

    residue = GF(PRIME)
    symbols = ModularSymbols(group, 2, sign=1, base_ring=residue).cuspidal_subspace()
    mod_basis = symbols.q_expansion_basis(precision + 1, algorithm="hecke")
    independent = matrix(
        residue, [[f[n] for n in range(1, precision + 1)] for f in mod_basis]
    )
    assert independent.rank() == genus
    assert independent.echelon_form() == series.change_ring(residue)

    results = {}
    for name, field in [("Q", QQ), ("F349", GF(PRIME))]:
        jets = series.change_ring(field)
        swap = action.change_ring(field)
        kernels = {}
        for depth in (5, 6, 7):
            # A cusp form has zero constant term. Depth d uses q^1 through q^(d-1).
            at_infinity = jets[:, : depth - 1]
            both = at_infinity.augment(swap * at_infinity)
            kernel = both.left_kernel().basis_matrix()
            kernels[str(depth)] = int(kernel.nrows())
            if depth == 6:
                assert kernel.nrows() == 1 and kernel * swap == kernel
                line = kernel.row(0)
                if field == QQ:
                    assert all(x.denominator() == 1 for x in line)
                expansion = line * jets
                assert expansion[5] == 1
        assert list(kernels.values()) == [3, 1, 0]
        results[name] = {
            "dimensions": kernels,
            "depth_six_line_in_echelon_basis": [int(x) for x in line],
            "w2_eigenvalue": 1,
        }
    return {
        "level": LEVEL,
        "weight": 2,
        "last_Fourier_exponent": precision,
        "genus": genus,
        "pivot_minor_determinant": str(minor.det()),
        "fields": results,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    raw = (json.dumps(compute(), indent=2) + "\n").encode()
    path = Path(__file__).with_suffix(".json")
    if args.check:
        assert raw == path.read_bytes()
    else:
        path.write_bytes(raw)


if __name__ == "__main__":
    main()
