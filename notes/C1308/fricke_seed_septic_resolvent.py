"""Replay the affine septic discriminant and local inertia checks."""

from collections import Counter
from hashlib import sha256
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
PRIMES = (2, 7, 11, 47, 349)
INPUTS = {
    "fricke_seed_product_order.json": "4696eabd6dc3a39fc23a60a74183b1a696b69be7c51c31a767b91e255098448b",
    "fricke_seed_maximal_order.json": "830636032858086f4b257b99934c8fbeefccb2a54416942465d6bc13165c5047",
    "fricke_descent_signs.json": "f8578241439bc1604b0cf9beb7cc83cd48c5b84167c9725416056abdc7fb15c7",
}


def read_pinned(name):
    data = (HERE / name).read_bytes()
    assert sha256(data).hexdigest() == INPUTS[name]
    return json.loads(data)


def factor_supported(value):
    factors = {}
    for p in PRIMES:
        exponent = 0
        while value % p == 0:
            value //= p
            exponent += 1
        if exponent:
            factors[str(p)] = exponent
    assert value == 1
    return factors


def multiply(left, right):
    a, b = left
    c, d = right
    return a*c % 7, (a*d+b) % 7


def generated(generators):
    closure = {(1, 0)}
    available = [(1, 0)]
    while available:
        current = available.pop()
        for generator in generators:
            product = multiply(current, generator)
            if product not in closure:
                closure.add(product)
                available.append(product)
    return frozenset(closure)


def orbits(group, points, action):
    remaining = set(points)
    blocks = []
    while remaining:
        point = min(remaining)
        orbit = {action(g, point) for g in group}
        blocks.append(orbit)
        remaining.difference_update(orbit)
    return blocks


def affine(element, point):
    a, b = element
    return (a*point+b) % 7


def affine_subgroup_types():
    group = [(a, b) for a in range(1, 7) for b in range(7)]
    trivial = frozenset({(1, 0)})
    subgroups = {trivial}
    pending = [trivial]
    while pending:
        subgroup = pending.pop()
        for element in group:
            if element in subgroup:
                continue
            larger = generated((*subgroup, element))
            if larger not in subgroups:
                subgroups.add(larger)
                pending.append(larger)
    assert len(subgroups) == 26
    types = Counter()
    for subgroup in subgroups:
        image_order = len({a for a, _ in subgroup})
        translation_order = sum(a == 1 for a, _ in subgroup)
        assert translation_order in (1, 7)
        septic_orbits = len(orbits(subgroup, range(7), affine))
        sextic_orbits = len(orbits(subgroup, range(1, 7), lambda g, x: g[0]*x % 7))
        difference = 1 - septic_orbits + sextic_orbits
        expected = sextic_orbits if translation_order == 7 else 0
        assert sextic_orbits == 6 // image_order and difference == expected
        types[(len(subgroup), translation_order, image_order,
               septic_orbits, sextic_orbits, difference)] += 1
    keys = ("subgroup_order", "translation_order", "image_order", "septic_orbits",
            "sextic_orbits", "septic_minus_sextic_codimension")
    return [{**dict(zip(keys, entry)), "subgroup_count": count} for entry, count in sorted(types.items())]


def local_at_349():
    seed = next(row for row in read_pinned("fricke_descent_signs.json") if row["t"] == 0)
    reduction = seed["local_data_over_K"]["349"]
    assert reduction == [[1, "I1", 1, 1, True], [1, "I3", 3, 1, True]]
    # The Tate inertia has order seven as 7 does not divide 1 or 3. Frobenius
    # multiplies the cyclotomic line by 349 modulo seven and acts by 1 on the quotient.
    decomposition = [(a, b) for a in (1, 349 % 7) for b in range(7)]
    inertia = [(1, b) for b in range(7)]
    infinity = 7

    def line_action(g, line):
        return infinity if line == infinity else affine(g, line)

    branches = []
    absolute_inertia = Counter()
    for orbit in orbits(decomposition, range(8), line_action):
        line = min(orbit)
        ramification = len({line_action(g, line) for g in inertia})
        assert len(orbit) == ramification
        stabilizer = [g for g in decomposition if line_action(g, line) == line]
        # On the normalized line vector the eigenvalue is a at infinity and
        # 1 elsewhere. The marked character is (line eigenvalue)^5 det^(-2).
        image = {pow(a if line == infinity else 1, 5, 7) * pow(a, -2, 7) % 7
                 for a, _ in stabilizer}
        multiplier = max(image)
        assert image in ({1}, {1, 6})
        frobenius_lifts = [(multiplier, b) for b in range(7)]
        cycle_types = sorted({tuple(sorted(map(len, orbits(generated([g]), range(7), affine))))
                              for g in frobenius_lifts})
        branches.append({"L_over_K_ramification": ramification, "L_over_K_residue_degree": 1,
                         "M_over_L_frobenius_order": len(image),
                         "septic_over_L_frobenius_cycle_types": cycle_types})
        # B/L is unramified at 349. Each branch has total residue degree seven
        # in B and therefore seven absolute inertia cycles of this length.
        absolute_inertia[ramification] += 7 * len(reduction)
    assert absolute_inertia == {1: 14, 7: 14}
    return {"K_split_multiplicative_types": [row[1] for row in reduction],
            "branches_at_each_K_prime": sorted(branches, key=lambda row: row["L_over_K_ramification"]),
            "absolute_septic_inertia_cycle_counts": absolute_inertia}


def certificate():
    subfield = read_pinned("fricke_seed_product_order.json")
    base, _, _ = map(int, subfield["subfield_absolute_discriminants"])
    marked = int(read_pinned("fricke_seed_maximal_order.json")["absolute_discriminant"])
    relative_norm, remainder = divmod(marked, base**6)
    assert remainder == 0
    septic = base**7 * relative_norm
    assert septic == base * marked
    relative_factors = factor_supported(relative_norm)
    septic_factors = factor_supported(septic)
    assert "349" not in relative_factors
    local = local_at_349()
    cycles = local["absolute_septic_inertia_cycle_counts"]
    degree = sum(length*count for length, count in cycles.items())
    assert degree == 16*7 and degree - sum(cycles.values()) == septic_factors["349"]
    # On a character line over F49, choose the F7-basis 1,g with g²=3.
    # The duals taking values (1,0) prescribe inertness at the marked
    # prime and complete splitting at its conjugate.
    for a in range(7):
        for b in range(7):
            if (a, b) == (0, 0):
                continue
            assert (a*a - 3*b*b) % 7 != 0
            assert sum((u*a+v*b) % 7 == 1 and (3*u*b+v*a) % 7 == 0
                       for u in range(7) for v in range(7)) == 1
    return {"schema": 1, "input_sha256": INPUTS, "affine_subgroups": affine_subgroup_types(),
            "normalized_asymmetric_functionals_on_each_nonzero_character_line": 1,
            "absolute_base_discriminant": factor_supported(base),
            "absolute_marked_discriminant": factor_supported(marked),
            "relative_septic_discriminant_norm": relative_factors,
            "absolute_septic_discriminant": septic_factors,
            "septic_absolute_degree": degree, "local_at_349": local}


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2, sort_keys=True))
