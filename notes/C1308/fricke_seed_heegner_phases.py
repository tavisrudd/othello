"""Resolve the local inducing characters for the two embeddings at level N0."""

import argparse
from hashlib import sha256
from itertools import product
import json
from pathlib import Path

from sage.all import ComplexBallField, GF, kronecker

from fricke_seed_elliptic_derivative import REAL, coefficients, enclosure, read_prime_table
from fricke_seed_heegner_geometry import LEVEL


CUTOFF = 100_000
COMPLEX = ComplexBallField(REAL.precision())


def roots(order):
    root = (2 * COMPLEX.gen(0) * REAL.pi() / order).exp()
    return [root**j for j in range(order)]


def fixed_point_values(q, twist_level, rational, irrational):
    """Group the ordinary q-expansion at the Fricke fixed point by residues."""
    decay = (-2 * REAL.pi() / REAL(twist_level).sqrt()).exp()
    root3 = REAL(3).sqrt()
    r = [REAL.zero() for _ in range(q)]
    s = [REAL.zero() for _ in range(q)]
    power = REAL.one()
    for n in range(1, CUTOFF+1):
        power *= decay
        j = n % q
        if rational[n]:
            r[j] += rational[n] * power
        if irrational[n]:
            s[j] += irrational[n] * power
    # Deligne and d(n) <= 2 sqrt(n) imply |a_n| <= 2 n.
    tail = 2 * decay**(CUTOFF+1) * ((CUTOFF+1)/(1-decay) + decay/(1-decay)**2)
    return [rj+root3*sj for rj, sj in zip(r, s)], [rj-root3*sj for rj, sj in zip(r, s)], tail


def choose_phases(q, twist_level, chi, candidates, rational, irrational):
    r, s, tail = fixed_point_values(q, twist_level, rational, irrational)
    accepted = []
    all_discrepancies = []
    for row in (r, s):
        value = sum((x * chi(j) for j, x in enumerate(row)), COMPLEX.zero())
        assert abs(value) > tail
        # Weight two gives f_chi(z)=epsilon_chi*conj(f_chi(z)) at z=i/sqrt(N).
        # The error in that equation from truncation is at most twice the tail.
        discrepancies = [abs(value - epsilon * value.conjugate()) for epsilon in candidates]
        possible = [j for j, discrepancy in enumerate(discrepancies)
                    if not discrepancy.lower() > (2*tail).upper()]
        assert len(possible) == 1
        accepted.append(possible[0])
        all_discrepancies.append([enclosure(d, REAL.zero()) for d in discrepancies])
    return accepted, {
        "twisted_level": twist_level,
        "tail": enclosure(tail, REAL.zero()),
        "discrepancies_positive_negative": all_discrepancies,
    }


def at_47(rational, irrational):
    residue = GF(47**2, "t")
    generator = residue.multiplicative_generator()
    norm_generator = int(generator**48)
    assert norm_generator == 5
    logs = {pow(norm_generator, j, 47): j for j in range(46)}
    trace = [int((generator**j).trace()) for j in range(47**2-1)]
    z12, z46, z47 = (roots(order) for order in (12, 46, 47))

    def chi(u):
        return z46[logs[u % 47]] if u % 47 else COMPLEX.zero()

    # The two order-twelve characters modulo inversion have exponents 1 and 5.
    # A global chi twists the local unit character by chi(Norm(u))^{-1}.
    # The local epsilon sum uses the inverse unit character and psi_47(x).
    exponents = (1, 5)
    away = chi(2)**8 * chi(349)
    candidates = [
        -away/47 * sum((z12[-r*j % 12] * z46[j % 46] * z47[-t % 47]
                        for j, t in enumerate(trace)), COMPLEX.zero())
        for r in exponents
    ]
    accepted, result = choose_phases(47, LEVEL, chi, candidates, rational, irrational)
    result.update({
        "residue_polynomial_increasing": list(map(int, residue.modulus().list())),
        "residue_generator": list(map(int, generator.polynomial().list())),
        "residue_generator_norm": norm_generator,
        "twist_generator": 5,
        "twist_generator_root_order": 46,
        "candidate_mu_generator_exponents_mod_12": exponents,
        "selected_mu_generator_exponents_mod_12": [exponents[j] for j in accepted],
        "mu_uniformizer": -1,
    })
    return result


def dyadic_unit_coordinates():
    """Use omega, 1+2 omega, and 1+4 omega modulo rational units."""
    odd = range(1, 16, 2)

    def canonical(pair):
        a, b = pair
        return min((j*a % 16, j*b % 16) for j in odd)

    def multiply(left, right):
        a, b = left
        c, d = right
        return canonical((a*c-b*d, a*d+b*c-b*d))

    generators = (0, 1), (1, 2), (1, 4)
    orders = 3, 2, 4
    powers = []
    for generator, order in zip(generators, orders):
        table = [(1, 0)]
        for _ in range(order):
            table.append(multiply(table[-1], generator))
        assert table.pop() == (1, 0)
        powers.append(table)
    coordinates = {
        multiply(multiply(powers[0][j], powers[1][k]), powers[2][l]): (j, k, l)
        for j, k, l in product(*(range(order) for order in orders))
    }
    assert len(coordinates) == 24
    units = {(a, b) for a, b in product(range(16), repeat=2) if a % 2 or b % 2}
    assert {canonical(unit) for unit in units} == coordinates.keys()
    return {unit: coordinates[canonical(unit)] for unit in units}


def at_2(rational, irrational):
    coordinates = dyadic_unit_coordinates()
    # The twist is even, with chi(5)=i on (Z/16)^*.
    logs = {((-1)**u * 5**v) % 16: v for u, v in product(range(2), range(4))}
    z4, z12 = roots(4), roots(12)

    def chi(u):
        return z4[logs[u % 16]] if u % 2 else COMPLEX.zero()

    exponents = (1, 3)
    candidate_epsilons = []
    conductors = []
    for r in exponents:
        def exponent(a, b):
            j, k, l = coordinates[(a, b)]
            norm = (a*a-a*b+b*b) % 16
            return (4*j + 6*k + 3*r*l - 3*logs[norm]) % 12

        conductor = next(k for k in range(1, 5)
                         if all(exponent(a, b) == 0 for a in range(1, 16, 2**k)
                                for b in range(0, 16, 2**k)))
        conductors.append(conductor)
        q = 2**conductor
        zq = roots(q)
        gauss = sum((z12[-exponent(a, b) % 12] * zq[-(2*a-b) % q]
                     for a, b in product(range(q), repeat=2) if a % 2 or b % 2),
                    COMPLEX.zero())
        candidate_epsilons.append((-1)**conductor * gauss/q * chi(47)**2 * chi(349))

    assert conductors == [3, 3]
    twist_level = LEVEL//2**8 * 2**(2*conductors[0])
    accepted, result = choose_phases(16, twist_level, chi, candidate_epsilons,
                                      rational, irrational)
    result.update({
        "unit_group_generators_in_basis_1_omega": [[0, 1], [1, 2], [1, 4]],
        "twist_value_at_minus_one": 1,
        "twist_value_at_five": "i",
        "mu_omega": "zeta_3",
        "mu_1_plus_2_omega": -1,
        "mu_uniformizer": -1,
        "candidate_mu_1_plus_4_omega_exponents_mod_4": exponents,
        "selected_mu_1_plus_4_omega_exponents_mod_4": [exponents[j] for j in accepted],
    })
    return result


def certificate(prime_table):
    _, rows = read_prime_table(prime_table, CUTOFF)
    digest = sha256("".join(f"{p} {a} {b}\n" for p, a, b in rows).encode()).hexdigest()
    twisted = [(p, int(kronecker(77, p))*a, int(kronecker(77, p))*b) for p, a, b in rows]
    rational, irrational = coefficients(twisted, CUTOFF, {2, 47, 349})
    return {"cutoff": CUTOFF,
            "canonical_signed_prime_prefix_sha256": digest,
            "additive_character": "exp(-2*pi*i*{x}_p)",
            "embeddings_in_order": ["positive_sqrt_3", "negative_sqrt_3"],
            "local_characters": {"2": at_2(rational, irrational), "47": at_47(rational, irrational)}}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prime-table", type=Path, required=True)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    result = (json.dumps(certificate(args.prime_table.read_text()),
                         sort_keys=True, separators=(",", ":"))+"\n").encode()
    if args.check:
        if result != Path(__file__).with_suffix(".json").read_bytes():
            raise SystemExit("The Heegner phase certificate differs from replay")
    else:
        print(result.decode(), end="")
