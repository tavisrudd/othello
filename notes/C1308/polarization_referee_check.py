"""Recount graph orbits by Burnside and extract indecomposable polarized factors."""

from collections import deque
from itertools import combinations, product
import json
from math import comb, prod

from sage.all import GF, QQ, ZZ, NumberField, PolynomialRing, block_diagonal_matrix, identity_matrix, matrix, pari
from sage.quadratic_forms.genera.genus import genera

F2 = GF(2)


def division_field_check():
    polynomial = PolynomialRing(QQ, "x")
    x = polynomial.gen()
    cubic = x**3 - 68229*x + 6852141
    field = NumberField(cubic, "u")
    roots = cubic.change_ring(field).roots(multiplicities=False)
    assert field.degree() == 3 and len(roots) == 3
    generators = [field(-1)] + [r - roots[(i+1)%3] for i, r in enumerate(roots)]
    products = [prod(subset) for j in range(1, 5) for subset in combinations(generators, j)]
    assert len(products) == 15 and all(not a.is_square() for a in products)
    return {"splitting_field_degree": 3, "nonsquare_products": 15,
            "four_division_degree": 3 * 2**len(generators)}


def conjugacy_class(n):
    """Every binary matrix satisfying x^2+x+1=0 has this rational canonical form."""
    if not n:
        return [matrix(F2, 0, 0)]
    block = matrix(F2, [[0, 1], [1, 1]])
    standard = block_diagonal_matrix([block] * (n//2))
    transvections = []
    for i, j in product(range(n), repeat=2):
        if i != j:
            g = identity_matrix(F2, n)
            g[i,j] = 1
            transvections.append(g)
    return matrix_orbit(standard, [(g, g) for g in transvections])


def matrix_orbit(start, action):
    visited = {tuple(start.list()): start}
    queue = deque([start])
    while queue:
        m = queue.popleft()
        for l, r in action:
            image = l*m*r
            key = tuple(image.list())
            if key not in visited:
                visited[key] = image
                queue.append(image)
    return list(visited.values())


def burnside_count(gram, choices):
    if choices[0].nrows() == 0:
        return 1, True
    kernel = gram.change_ring(F2).right_kernel().basis_matrix()
    integral = kernel.change_ring(ZZ)
    pairing = matrix(F2, matrix(ZZ, integral*gram*integral.T/2))
    candidates = [s for s in choices if s.T*pairing == pairing*s]
    if not candidates:
        return 0, pairing.is_alternating()
    generators = pari(gram).qfauto()[1]
    # Act on row coordinates. The induced column matrix is its transpose.
    gens = [kernel.solve_left(kernel*matrix(F2,g).T).T for g in generators]
    unit = identity_matrix(F2, kernel.nrows())
    group = matrix_orbit(unit, [(g, unit) for g in gens])
    fixed_sum = sum(h*s == s*h for h in group for s in candidates)
    count, remainder = divmod(fixed_sum, len(group))
    assert remainder == 0
    return count, pairing.is_alternating()


def product_counts(counts):
    """Euler product for multisets of geometrically indecomposable polarized factors."""
    ways = [1] + [0]*(len(counts)-1)
    indecomposable = [0]
    for r, total in enumerate(counts[1:], 1):
        new = total - ways[r]
        assert new >= 0
        indecomposable.append(new)
        if not new:
            continue
        prior = ways[:]
        for degree in range(r, len(counts)):
            for copies in range(1, degree//r+1):
                ways[degree] += prior[degree-copies*r] * comb(new+copies-1, copies)
    assert ways == counts
    return indecomposable


def main():
    choices = {n: conjugacy_class(n) for n in (0, 2, 4)}
    assert [len(choices[n]) for n in (0, 2, 4)] == [1, 2, 112]
    totals, alternating_totals = [1], [1]
    rows = []
    for rank in range(1, 6):
        genera_count = lattice_count = orbit_count = alternating_count = 0
        for a in range(0, rank+1, 2):
            for b in range(rank+1):
                for genus in genera((rank, 0), 2**a*3**b, max_scale=6):
                    reps = genus.representatives()
                    assert sum(QQ(1)/ZZ(pari(q).qfauto()[0]) for q in reps) == genus.mass()
                    assert all(q.elementary_divisors()[-1].divides(6) for q in reps)
                    for gram in reps:
                        count, alternating = burnside_count(gram, choices[a])
                        orbit_count += count
                        if alternating:
                            alternating_count += count
                    genera_count += 1
                    lattice_count += len(reps)
        totals.append(orbit_count)
        alternating_totals.append(alternating_count)
        rows.append({"rank": rank, "genera": genera_count, "lattices": lattice_count,
                     "polarized_classes": orbit_count})
    indecomposable = product_counts(totals)
    alternating_indecomposable = product_counts(alternating_totals)
    assert (totals[5], indecomposable[5], alternating_indecomposable[5]) == (80, 4, 2)
    for row in rows:
        r = row["rank"]
        row["indecomposable_classes"] = indecomposable[r]
        row["product_classes"] = totals[r] - indecomposable[r]
        row["alternating_classes"] = alternating_totals[r]
        row["alternating_indecomposable"] = alternating_indecomposable[r]
    print(json.dumps({"schema": 1, "ranks": rows, "kummer": division_field_check()},
                     indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
