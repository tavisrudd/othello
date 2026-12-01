"""Select and check mixed sources at the two marked repair primes."""

import argparse
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path

from sage.all import ZZ, gcd, pari

from fricke_seed_product_order import BAD_PRIMES, DEGREE, canonical_json
from fricke_seed_targeted_relations import basis_values, lift_mark, meet_in_middle, norm_records
from fricke_seed_virtual_screen import BASIS_SHA256, remove_prime_support, shared_prime_support


HERE = Path(__file__).resolve().parent
MARKS = ((367, 162, 39, 223), (1373, 897, 536, 369))
PRIMES = tuple(mark[0] for mark in MARKS)
PREVIOUS_PRIMES = (23, 76303)
POOL_SIZE = 8
SEARCHES = (
    ((1, 0), (0,), (1, 2, 3)),
    ((0, 1), (1,), (1, 2, 3)),
    ((1, 1), (0, 1), (3, 4)),
)


def read_old_records(data, basis, old_certificate):
    prior = old_certificate["result"]["hits_with_exact_norm_and_local_valuation_checks"]
    records = norm_records(data, basis, [row["basis_terms"] for row in prior])
    assert len(records) == len(prior)
    assert all(separable == old["separable"]
               for (_, _, _, separable), old in zip(records, prior))
    return [row for row in records if not row[3]]


def select_sources(data, basis, residues, used_norms):
    """Select first eligible rows by weight and lexicographic signed tuple."""
    sources, searches = [], []
    for signature, columns, weights in SEARCHES:
        projected = [tuple(row[i] for i in columns) for row in residues]
        moduli = tuple(PRIMES[i] for i in columns)
        examined = 0
        counts = []
        retained = []
        for weight in weights:
            count, hits = meet_in_middle(projected, moduli, weight, True)
            counts.append([weight, count])
            for start in range(0, len(hits), 16):
                for term, norm, linear, separable in norm_records(data, basis, hits[start:start+16]):
                    examined += 1
                    if (separable or gcd(norm, 7*23*76303) != 1 or abs(norm) in used_norms
                            or tuple(norm.valuation(p) for p in PRIMES) != signature):
                        continue
                    for j, (p, value) in enumerate(zip(PRIMES, signature)):
                        marked_residue = sum(sign*residues[i][j] for i, sign in term) % p
                        assert (marked_residue == 0) == bool(value)
                        if value:
                            assert linear % p
                    used_norms.add(abs(norm))
                    retained.append((term, norm, linear, separable))
                    if len(retained) == POOL_SIZE:
                        break
                if len(retained) == POOL_SIZE:
                    break
            if len(retained) == POOL_SIZE:
                break
        assert len(retained) == POOL_SIZE
        sources.extend(retained)
        searches.append({
            "marked_valuations": signature,
            "modular_hit_counts_by_weight": counts,
            "eligibility_prefix_size": examined,
            "retained_count": len(retained),
        })
    return sources, searches


def joint_obstructions(records):
    """Produce disjoint good-prime valuation witnesses for all retained rows."""
    norms = [abs(norm) for _, norm, _, _ in records]
    assert len(set(norms)) == len(records)
    ordinary_norms = []
    for norm in norms:
        for prime in (*BAD_PRIMES, *PREVIOUS_PRIMES, *PRIMES):
            norm //= prime**norm.valuation(prime)
        ordinary_norms.append(norm)

    obstructions = []
    digest = sha256()
    for row, norm, shared in zip(records, ordinary_norms, shared_prime_support(ordinary_norms)):
        term, exact_norm, linear, separable = row
        assert not separable
        private = remove_prime_support(norm, linear*shared)
        assert not private.nth_root(7, truncate_mode=True)[1]
        digest.update(canonical_json([term, str(exact_norm), str(linear), str(private)]))
        obstructions.append({
            "basis_terms": term,
            "norm_valuations_at_367_1373": [int(exact_norm.valuation(p)) for p in PRIMES],
            "private_nonseventh_cofactor_bits": int(private.nbits()),
        })
    return obstructions, digest.hexdigest()


def verify(data, basis, old_certificate):
    fields = ([Fraction(v) for v in data["base_polynomial"]],
              [[Fraction(v) for v in row] for row in data["cubic_over_KH"]],
              [[Fraction(v) for v in row] for row in data["quadratic_over_KH"]])
    for mark in MARKS:
        assert ZZ(mark[0]).is_prime() and lift_mark(mark, *fields, 1) == mark
    residues = list(zip(*(basis_values(basis, mark, mark[0]) for mark in MARKS)))
    old = read_old_records(data, basis, old_certificate)
    used_norms = {abs(norm) for _, norm, _, _ in old}
    new, searches = select_sources(data, basis, residues, used_norms)
    obstructions, digest = joint_obstructions(old+new)
    return {
        "marked_ideals_p_z_X_Y": MARKS,
        "basis_residues": residues,
        "searches": searches,
        "selected_sources": [
            {"basis_terms": term, "marked_valuations": proof["norm_valuations_at_367_1373"],
             "linear_coefficient_mod_367_1373": [int(linear % p) for p in PRIMES],
             "private_nonseventh_cofactor_bits": proof["private_nonseventh_cofactor_bits"]}
            for (term, _, linear, _), proof in zip(new, obstructions[len(old):])
        ],
        "previous_nonseparable_obstructions": obstructions[:len(old)],
        "ordered_joint_norm_trace_private_cofactor_sha256": digest,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("basis", type=Path, help="basis from fricke_seed_maximal_order.py --export-basis")
    parser.add_argument("--check", action="store_true", help="verify the adjacent certificate")
    args = parser.parse_args()

    basis_bytes = args.basis.read_bytes()
    basis_hash = sha256(basis_bytes).hexdigest()
    if basis_hash != BASIS_SHA256:
        raise SystemExit("The basis differs from the certified maximal-order export.")
    basis = [[Fraction(v) for v in row] for row in json.loads(basis_bytes)]
    assert len(basis) == DEGREE and all(len(row) == DEGREE for row in basis)
    field_bytes = (HERE / "fricke_seed_marked_field.json").read_bytes()
    previous_bytes = (HERE / "fricke_seed_targeted_relations.json").read_bytes()
    pari.allocatemem(30_000_000, 300_000_000, silent=True)
    output = canonical_json({
        "schema": 1, "maximal_basis_sha256": basis_hash,
        "marked_field_sha256": sha256(field_bytes).hexdigest(),
        "targeted_relation_sha256": sha256(previous_bytes).hexdigest(),
        "result": verify(json.loads(field_bytes), basis, json.loads(previous_bytes)),
    })
    if args.check:
        if output != (HERE / "fricke_seed_repair_sources.json").read_bytes():
            raise SystemExit("Repair-source certificate differs from replay.")
    else:
        print(output.decode(), end="")


if __name__ == "__main__":
    main()
