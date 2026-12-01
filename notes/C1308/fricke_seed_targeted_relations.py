"""Verify signed short relations at three marked degree-one primes."""

import argparse
from bisect import bisect_right
from collections import defaultdict
from fractions import Fraction
from hashlib import sha256
from itertools import combinations, product
import json
from pathlib import Path

from sage.all import ZZ, pari

from fricke_seed_product_order import BAD_PRIMES, BASE_DEGREE, DEGREE, canonical_json
from fricke_seed_virtual_screen import (
    BASIS_SHA256, exact_norm_trace, remove_prime_support, shared_prime_support,
)


HERE = Path(__file__).resolve().parent
MARKS = ((76303, 16849, 68657, 54659), (23, 21, 10, 12), (23, 21, 6, 11))
ALPHA = ((0, 1), (49, 1))


def evaluate(coefficients, value, modulus):
    result = 0
    for coefficient in reversed(coefficients):
        result = (result * value + coefficient) % modulus
    return result


def reduce(coefficient, modulus):
    return coefficient.numerator * pow(coefficient.denominator, -1, modulus) % modulus


def tower_values(mark, modulus):
    _, z, x, y = mark
    return [pow(z, k, modulus) * pow(x, j, modulus) * pow(y, i, modulus) % modulus
            for i in range(2) for j in range(3) for k in range(BASE_DEGREE)]


def basis_values(basis, mark, modulus):
    values = tower_values(mark, modulus)
    return [sum(reduce(c, modulus) * v for c, v in zip(row, values)) % modulus for row in basis]


def lift_mark(mark, base, cubic, quadratic, exponent):
    """Lift each simple root in the triangular tower at the marked prime."""
    prime, z, x, y = mark

    def relative(polynomial, z, modulus):
        return [evaluate([reduce(c, modulus) for c in row], z, modulus)
                for row in polynomial] + [1]

    def lift(coefficients, value, modulus):
        derivative = [i*c for i, c in enumerate(coefficients) if i]
        step = evaluate(coefficients, value, modulus)
        inverse = pow(evaluate(derivative, value, prime), -1, prime)
        assert step % (modulus//prime) == 0
        root = (value-step*inverse) % modulus
        assert evaluate(coefficients, root, modulus) == 0
        return root

    reduced_base = [reduce(c, prime) for c in base]
    for coefficients, value in ((reduced_base, z), (relative(cubic, z, prime), x),
                                (relative(quadratic, z, prime), y)):
        assert evaluate(coefficients, value, prime) == 0
        assert evaluate([i*c for i, c in enumerate(coefficients) if i], value, prime) != 0
    for level in range(2, exponent+1):
        modulus = prime**level
        z = lift([reduce(c, modulus) for c in base], z, modulus)
        x = lift(relative(cubic, z, modulus), x, modulus)
        y = lift(relative(quadratic, z, modulus), y, modulus)
    return prime, z, x, y


def signed_sums(rows, moduli, weight, normalize):
    initial_sign = (1,) if normalize else ()
    patterns = [(initial_sign + tail)
                for tail in product((1, -1), repeat=weight-len(initial_sign))]
    for indices in combinations(range(len(rows)), weight):
        values = [rows[i] for i in indices]
        for signs in patterns:
            residue = tuple(sum(s*v[j] for s, v in zip(signs, values)) % p
                            for j, p in enumerate(moduli))
            yield residue, tuple(zip(indices, signs))


def meet_in_middle(rows, moduli, weight, include_hits):
    """Match canonical left and right halves with disjoint ordered indices."""
    if weight == 1:
        hits = [row for residue, row in signed_sums(rows, moduli, 1, True) if not any(residue)]
        return len(hits), hits if include_hits else []
    split = (weight+1)//2
    right = defaultdict(list)
    for residue, row in signed_sums(rows, moduli, weight-split, False):
        right[residue].append(row)
    count, hits = 0, []
    for residue, row in signed_sums(rows, moduli, split, True):
        matches = right.get(tuple(-v % p for v, p in zip(residue, moduli)))
        if matches:
            # Combinations supply buckets ordered by their first index.
            start = bisect_right(matches, row[-1][0], key=lambda tail: tail[0][0])
            count += len(matches)-start
            if include_hits:
                hits.extend(row+tail for tail in matches[start:])
    return count, sorted(hits)


def norm_records(data, basis, terms):
    base = pari.Polrev(data["base_polynomial"], "z")

    def coefficient(row):
        return pari.Mod(pari.Polrev([pari(str(v)) for v in row], "z"), base)

    cubic = pari.Polrev([coefficient(row) for row in data["cubic_over_KH"]] + [1], "y")
    constant, linear = map(coefficient, data["quadratic_over_KH"])
    rows = [[coefficient(row[j:j+BASE_DEGREE]) for j in range(0, DEGREE, BASE_DEGREE)]
            for row in basis]
    records = []
    for term in terms:
        row = [sum(s*rows[i][j] for i, s in term) for j in range(6)]
        separable = all(row[i]*row[j+3] == row[j]*row[i+3] for i, j in combinations(range(3), 2))
        a, b = (pari.Polrev(row[offset:offset+3], "y") for offset in (0, 3))
        norm, coefficient = exact_norm_trace(a, b, constant, linear, cubic)
        records.append((term, norm, coefficient, separable))
    return records


def evidence_for_hits(data, basis, fields, terms):
    exact = norm_records(data, basis, terms)
    assert len({abs(n) for _, n, _, _ in exact}) == len(exact)
    precisions = [1+max(n.valuation(mark[0]) for _, n, _, _ in exact) for mark in MARKS]
    adjusted_values = []
    for mark, exponent in zip(MARKS, precisions):
        lifted = lift_mark(mark, *fields, exponent)
        modulus = mark[0]**exponent
        adjusted_values.append(basis_values(basis, lifted, modulus))

    outside_marked_primes = []
    for _, norm, _, _ in exact:
        cofactor = abs(norm)
        for prime in (*BAD_PRIMES, 23, 76303):
            cofactor //= prime**cofactor.valuation(prime)
        outside_marked_primes.append(cofactor)
    supports = shared_prime_support(outside_marked_primes)
    digest = sha256()
    result = []
    for (term, norm, linear, separable), cofactor, shared in zip(exact, outside_marked_primes, supports):
        private = remove_prime_support(cofactor, shared*linear)
        residual = not private.nth_root(7, truncate_mode=True)[1]
        valuations = []
        for mark, exponent, values in zip(MARKS, precisions, adjusted_values):
            prime = mark[0]
            residue = ZZ(sum(s*values[i] for i, s in term) % prime**exponent)
            assert residue
            valuations.append(int(residue.valuation(prime)))
        v23, v76303 = (int(norm.valuation(p)) for p in (23, 76303))
        assert 0 < valuations[0] <= v76303
        assert min(valuations[1:]) > 0 and sum(valuations[1:]) <= v23
        digest.update(canonical_json([term, str(norm), str(linear), str(private)]))
        result.append({
            "basis_terms": term, "marked_valuations": valuations,
            "norm_valuations": [v76303, v23], "separable": separable,
            "private_obstruction_bits": int(private.nbits()),
            "private_simple_valuation_obstruction": residual,
        })
    return result, digest.hexdigest()


def verify(data, basis):
    fields = ([Fraction(v) for v in data["base_polynomial"]],
              [[Fraction(v) for v in row] for row in data["cubic_over_KH"]],
              [[Fraction(v) for v in row] for row in data["quadratic_over_KH"]])
    for mark in MARKS:
        assert ZZ(mark[0]).is_prime()
        assert lift_mark(mark, *fields, 1) == mark
    assert len(set(MARKS)) == len(MARKS)
    moduli = tuple(mark[0] for mark in MARKS)
    residues = list(zip(*(basis_values(basis, mark, mark[0]) for mark in MARKS)))
    counts = {}
    full = {}
    for size in range(1, 4):
        for columns in combinations(range(3), size):
            rows = [tuple(row[i] for i in columns) for row in residues]
            projected_moduli = tuple(moduli[i] for i in columns)
            count = []
            for weight in range(1, 6 if size == 3 else 5):
                matches, hits = meet_in_middle(rows, projected_moduli, weight, size == 3)
                count.append(matches)
                if size == 3:
                    full[weight] = hits
            counts["".join(str(i) for i in columns)] = count
    assert full[1] == [] and full[2] == [ALPHA]
    records, digest = evidence_for_hits(data, basis, fields, [h for hits in full.values() for h in hits])
    assert records[0]["marked_valuations"] == [1, 1, 1] and records[0]["norm_valuations"] == [1, 2]
    return {
        "marked_ideals_p_z_X_Y": MARKS, "basis_residues": residues,
        "counts_by_mark_indices_in_weight_order": counts,
        "hits_with_exact_norm_and_local_valuation_checks": records,
        "distinct_absolute_norm_count": len(records),
        "nonseparable_with_private_obstruction": sum(
            not row["separable"] and row["private_simple_valuation_obstruction"] for row in records
        ),
        "ordered_exact_norm_trace_private_cofactor_sha256": digest,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("basis", type=Path, help="basis from fricke_seed_maximal_order.py --export-basis")
    parser.add_argument("--check", action="store_true", help="verify the adjacent certificate")
    args = parser.parse_args()
    basis = args.basis.read_bytes()
    basis_hash = sha256(basis).hexdigest()
    if basis_hash != BASIS_SHA256:
        raise SystemExit("The basis differs from the certified maximal-order export.")
    source = (HERE / "fricke_seed_marked_field.json").read_bytes()
    rows = [[Fraction(v) for v in row] for row in json.loads(basis)]
    assert len(rows) == DEGREE and all(len(row) == DEGREE for row in rows)
    pari.allocatemem(30_000_000, 300_000_000, silent=True)
    output = canonical_json({
        "schema": 1, "maximal_basis_sha256": basis_hash,
        "marked_field_sha256": sha256(source).hexdigest(),
        "result": verify(json.loads(source), rows),
    })
    if args.check:
        if output != (HERE / "fricke_seed_targeted_relations.json").read_bytes():
            raise SystemExit("Targeted-relation certificate differs from replay.")
    else:
        print(output.decode(), end="")


if __name__ == "__main__":
    main()
