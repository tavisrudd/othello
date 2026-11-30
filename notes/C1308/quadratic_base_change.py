"""Finite checks for quadratic base change of powers of elliptic curve 324c2."""

import json
from collections import Counter
from itertools import combinations, product


def frobenius_witnesses():
    # Count affine solutions and add the point at infinity.
    traces = {}
    for p in (5, 7, 13, 23):
        squares = Counter(y * y % p for y in range(p))
        order = 1 + sum(squares[(x**3 - 189*x - 999) % p] for x in range(p))
        traces[p] = p + 1 - order
    rows = []
    for ell, split, nonsplit in ((5, 13, 7), (7, 23, 5), (11, 13, 7), (13, 7, 5)):
        pair = []
        for p, symbol in ((split, 1), (nonsplit, -1)):
            trace = traces[p]
            discriminant = trace**2 * (trace**2 - 4*p) % ell
            assert pow(discriminant, (ell - 1)//2, ell) == symbol % ell
            pair.append([p, trace, discriminant])
        rows.append(dict(ell=ell, split=pair[0], nonsplit=pair[1]))
    return rows


def exceptional_frobenius():
    # The other three order-three lines on E and its isogenous neighbour.
    polynomials = [(-9, -297, -1323), (3, -9, 9)]
    rows = []
    for p in (7, 31):
        roots = [[x for x in range(p) if (x**3+a*x*x+b*x+c) % p == 0]
                 for a, b, c in polynomials]
        rows.append(dict(p=p, original=roots[0], neighbour=roots[1]))
    assert [(len(r["original"]), len(r["neighbour"])) for r in rows] == [(3, 0), (0, 3)]
    return rows


def matmul(left, right, modulus):
    a, b, c, d = left
    e, f, g, h = right
    return tuple(x % modulus for x in (a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h))


def add(left, right, scale, modulus):
    return tuple((x + scale*y) % modulus for x, y in zip(left, right))


def two_adic_orders():
    identity = (1, 0, 0, 1)
    rotation = (0, 3, 1, 3)
    powers = (identity, rotation, matmul(rotation, rotation, 4))
    assert matmul(powers[-1], rotation, 4) == identity
    residues = list(product(range(2), repeat=4))
    residual_order = {tuple(x % 2 for x in r) for r in powers}
    residual_order.add((0, 0, 0, 0))
    full_order = {m for m in product(range(4), repeat=4)
                  if tuple(x % 2 for x in m) in residual_order}
    rows = []
    for functional in residues:
        linear = lambda a: sum(x*y for x, y in zip(functional, a)) % 2
        if any(linear(a) != linear(matmul(matmul(rotation, a, 2), powers[2], 2))
               for a in residues):
            continue
        subgroup = {matmul(add(identity, a, 2, 4), r, 4)
                    for a in residues if not linear(a) for r in powers}
        assert all(matmul(a, b, 4) in subgroup for a in subgroup for b in subgroup)
        span = {(0, 0, 0, 0)}
        for g in sorted(subgroup):
            if g not in span:
                span = {add(v, g, k, 4) for v in span for k in range(4)}
        assert span == full_order
        rows.append(dict(character=list(functional), group=len(subgroup), order=len(span)))
    assert sorted(r["group"] for r in rows) == [24, 24, 24, 48]
    return rows


def canonical_line(v):
    first = next(x for x in v if x)
    return tuple(first*x % 3 for x in v)


def dot(a, b):
    return sum(x*y for x, y in zip(a, b)) % 3


def level_three():
    vectors = list(product(range(3), repeat=5))
    zero = vectors[0]
    lines = sorted({canonical_line(v) for v in vectors if v != zero and not dot(v, v)})
    planes = {}
    for u, v in combinations(lines, 2):
        if not dot(u, v):
            plane = tuple(sorted((u, v, canonical_line(add(u, v, 1, 3)),
                                  canonical_line(add(u, v, 2, 3)))))
            planes[plane] = plane[:2]
    bases = [(), *((v,) for v in lines), *planes.values()]
    rows = []
    for dim in range(3):
        counts = Counter()
        supports = set()
        for basis in (b for b in bases if len(b) == dim):
            orthogonal = [v for v in vectors if all(not dot(v, w) for w in basis)]
            section = {tuple(dot(v, w) for w in basis): v for v in vectors}
            assert len(orthogonal) * len(section) == 3**5
            missing = [i for i in range(5) if all(w[i] == 0 for w in basis)]
            assert missing
            supports.add(5-len(missing))
            counts["spaces"] += 1
            for upper in product(range(3), repeat=dim*(dim+1)//2):
                form = [[0]*dim for _ in basis]
                for (i, j), value in zip(((i,j) for i in range(dim)
                                          for j in range(i, dim)), upper):
                    form[i][j] = form[j][i] = value
                lifts = [(section[tuple(row)], w) for row, w in zip(form, basis)]
                # The kernel contains (W-perp,0). Its other generators are (x,w).
                # The unipotent moves x by w; conjugation changes one sign.
                assert all(w in orthogonal for _, w in lifts)
                assert all(dot(x, v) == dot(w, y) for x, w in lifts for y, v in lifts)
                counts["quadratic"] += 1
                counts["rational"] += all(x in orthogonal for x, _ in lifts)
        rows.append(dict(dimension=dim, support=sorted(supports), **counts))
    assert [(r["spaces"], r["quadratic"], r["rational"]) for r in rows] == [
        (1, 1, 1), (40, 120, 40), (40, 1080, 40)]
    return rows


def marked_actions():
    # Use 5 for the point at infinity in the projective line over F_5.
    actions = set()
    for a, b, c, d in product(range(5), repeat=4):
        if (a*d-b*c) % 5 != 1:
            continue
        images = []
        for u, v in [(x, 1) for x in range(5)] + [(1, 0)]:
            x, y = (a*u+b*v) % 5, (c*u+d*v) % 5
            images.append(x*pow(y, -1, 5) % 5 if y else 5)
        actions.add(tuple(images))
    compose = lambda p, q: tuple(p[x] for x in q)
    identity = tuple(range(6))
    involutions = {p for p in actions if p != identity and compose(p, p) == identity}
    one = min(involutions)
    conjugates = {compose(compose(g, one), tuple(g.index(i) for i in identity))
                  for g in actions}
    assert conjugates == involutions
    fixed = {sum(x == y for x, y in zip(p, identity)) for p in involutions}
    assert fixed == {2}
    center = [g for g in actions if all(compose(g, p) == compose(p, g) for p in actions)]
    assert center == [identity] and len(actions) == 60 and len(involutions) == 15
    return dict(group=len(actions), involutions=len(involutions), fixed_positions=2,
                plus_dimension=3, minus_dimension=2)


if __name__ == "__main__":
    print(json.dumps(dict(schema=1, frobenius_squares=frobenius_witnesses(),
                          exceptional_frobenius=exceptional_frobenius(),
                          mod_four=two_adic_orders(), level_three=level_three(),
                          marked_group=marked_actions()), indent=2, sort_keys=True))
