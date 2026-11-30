"""Certify which products of the proposed inputs have seventh-power ideals."""

import json
from collections import Counter

from sage.all import EllipticCurve, GF, Matrix, ZZ, pari, set_random_seed

from selmer_descent_rows import HERE, Marking, WEIGHTS


def projected_divisor(nf, modulus, conjugates, coordinates, labels):
    value = nf.nfbasistoalg(pari.Col(coordinates)).lift()
    divisor = Counter()
    for root, weight in zip(conjugates, WEIGHTS):
        image = value.subst(modulus.variable(), root)
        factorization = nf.idealfactor(image)
        for prime, valuation in zip(factorization[0], factorization[1]):
            p = int(prime[0])
            if p not in labels:
                labels[p] = {str(P[1]): i for i, P in enumerate(nf.idealprimedec(p))}
            divisor[p, labels[p][str(prime[1])]] += weight * int(valuation)
    return {prime: n % 7 for prime, n in divisor.items() if n % 7}


def isolated_norm_primes(marked, nf, reserved):
    inputs = json.loads((HERE / "selmer_descent_sum_inputs.json").read_text())
    bases = []
    for _, bnf, embed in marked.intermediate_models():
        bases.append([nf.nfalgtobasis(pari(embed(x).polynomial())) for x in bnf[6].nf_get_zk()])

    def combination(basis, indices):
        return sum((1 if j > 0 else -1) * basis[abs(j)-1] for j in indices)

    remaining = {}
    for i, (quadratic, cubic, sign) in enumerate(inputs):
        value = sign*combination(bases[0], quadratic) + combination(bases[1], cubic)
        norm = abs(ZZ(nf.nfeltnorm(value)))
        assert 0 < norm <= 2*10**16
        remaining[i] = {int(p): int(e) for p, e in norm.factor(proof=True)
                        if p not in reserved and p not in (2, 7, 11)}

    # A prime dividing just this norm to order one supplies a nonzero pivot
    # in the projected divisor, since it is unramified and the prime has degree one.
    counts = Counter(p for factors in remaining.values() for p in factors)
    rounds = []
    while remaining:
        removed = [i for i, factors in remaining.items()
                   if any(e == 1 and counts[p] == 1 for p, e in factors.items())]
        if not removed:
            break
        for i in removed:
            counts.subtract(remaining.pop(i).keys())
        rounds.append(len(removed))
    return {"inputs": len(inputs), "independent_columns": sum(rounds),
            "removed_per_round": rounds, "remaining_indices": sorted(remaining)}


def certificate():
    set_random_seed(0)
    marked = Marking(EllipticCurve([0, -1, 0, -77, 289]))
    modulus = pari(marked.field.defining_polynomial())
    nf = pari.nfinit(modulus)
    roots = [pari.Mod(pari(x.polynomial()), modulus) for x in marked.conjugates]
    inputs = json.loads((HERE / "selmer_descent_relation_inputs.json").read_text())
    columns, labels = [], {}
    for coordinates in inputs:
        assert len(coordinates) == marked.field.degree()
        columns.append(projected_divisor(nf, modulus, roots, coordinates, labels))
    primes = sorted({p for column in columns for p in column})
    matrix = Matrix(GF(7), [[column.get(p, 0) for column in columns] for p in primes])
    kernel = matrix.right_kernel_matrix()
    pivots = matrix.transpose().pivots()
    minor = matrix.matrix_from_rows(pivots)
    reserved = {int(p) for x in inputs for p, _ in abs(ZZ(nf.nfeltnorm(pari.Col(x)))).factor(proof=True)}
    isolated = isolated_norm_primes(marked, nf, reserved)
    assert not isolated["remaining_indices"]
    return {
        "short_sum_norm_elimination": isolated,
        "joint_divisor_rank": isolated["independent_columns"] + int(matrix.rank()),
        "inputs": len(inputs),
        "rank": int(matrix.rank()),
        "right_kernel_basis": [list(map(int, row)) for row in kernel],
        "independent_valuation_rows": [primes[i] for i in pivots],
        "minor_mod_7": int(minor.det()) if minor.is_square() else None,
    }


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
