"""Tame torsion transport for Brandt correspondences on the 29 marked midpoints."""

import argparse
from collections import Counter
from hashlib import sha256, shake_256
from math import gcd
from pathlib import Path
import json

from sage.all import EllipticCurve, EllipticCurve_from_j, GF, PolynomialRing
from sage.schemes.elliptic_curves.ell_finite_field import supersingular_j_polynomial

Q = 349
HERE = Path(__file__).resolve().parent


def coordinates(x, degree):
    return tuple(map(int, x.polynomial().padded_list(degree)))


def canonical_sign(x):
    return min((x, -x), key=lambda a: coordinates(a, a.parent().degree()))


def fixed_field(base, degree):
    ring = PolynomialRing(base, 'x')
    x = ring.gen()
    for b in range(1, Q):
        for a in range(1, 10):
            poly = x**degree + a*x + b
            if poly.is_irreducible():
                return base.extension(poly, 'v')
    raise ArithmeticError('No trinomial in the specified range')


def short_model(j, twist):
    E = EllipticCurve_from_j(j)
    if E.trace_of_frobenius() == 2*Q:
        E = E.quadratic_twist(twist)
    assert E.trace_of_frobenius() == -2*Q and E.a_invariants()[:3] == (0, 0, 0)
    return E


def projective(matrix, n):
    unit = next(x for x in matrix if gcd(x, n) == 1)
    return tuple(x*pow(unit, -1, n) % n for x in matrix)


def product(left, right, n):
    a, b, c, d = left
    w, x, y, z = right
    return projective((a*w+b*y, a*x+b*z, c*w+d*y, c*x+d*z), n)


class TorsionChart:
    def __init__(self, curve, embed, modulus, residue_degree, index):
        self.modulus = modulus
        self.field = embed(curve.a4()).parent()
        self.curve = EllipticCurve(self.field, [embed(curve.a4()), embed(curve.a6())])
        p = 2 if modulus == 16 else 47
        cofactor, rem = divmod(abs((-Q)**residue_degree - 1), modulus)
        assert rem == 0
        points, reduced = [], set()
        for trial in range(200):
            degree = 2*residue_degree
            raw = shake_256(f'{modulus}:{index}:{trial}'.encode()).digest(2*degree)
            x = self.field([int.from_bytes(raw[i:i+2], 'little') % Q for i in range(0, len(raw), 2)])
            rhs = x**3 + self.curve.a4()*x + self.curve.a6()
            if not rhs.is_square():
                continue
            P = cofactor * self.curve(x, canonical_sign(rhs.sqrt()))
            pP = (modulus//p) * P
            if pP.is_zero() or pP in reduced:
                continue
            assert (modulus*P).is_zero()
            points.append(P)
            if len(points) == 2:
                break
            reduced = {i*pP for i in range(p)}
        assert len(points) == 2
        self.P, self.R = points
        unit = self.P.weil_pairing(self.R, modulus, algorithm='pari')
        assert unit.multiplicative_order() == modulus
        self.lookup = {unit**i: i for i in range(modulus)}
        self.embed = embed

    def coefficients(self, point):
        n = self.modulus
        return (self.lookup[point.weil_pairing(self.R, n, algorithm='pari')],
                self.lookup[self.P.weil_pairing(point, n, algorithm='pari')])

    def transport(self, target, xmap, frobenius=False):
        # For a normalized separable isogeny the y-map is its x-derivative times y.
        # A change to the destination model contributes a common y-scaling.
        # Three x-values determine the relative sign of the two recovered columns.
        num, den = xmap.numerator(), xmap.denominator()
        numerator = [self.embed(c) for c in num.list()]
        denominator = [self.embed(c) for c in den.list()]

        def image_x(point):
            x = point[0]**Q if frobenius else point[0]
            return horner(numerator, x) / horner(denominator, x)

        x1, x2, x3 = map(image_x, (self.P, self.R, self.P + self.R))
        point1, point2 = target.curve.lift_x(x1), target.curve.lift_x(x2)
        if (point1 + point2)[0] != x3:
            point2 = -point2
        assert (point1 + point2)[0] == x3
        a, c = target.coefficients(point1)
        b, d = target.coefficients(point2)
        assert gcd(a*d-b*c, self.modulus) == 1
        return projective((a, b, c, d), self.modulus)


def horner(coeffs, value):
    acc = value.parent().zero()
    for c in reversed(coeffs):
        acc = acc*value + c
    return acc


def geometry(field, primes):
    poly = supersingular_j_polynomial(Q, use_cache=False).change_ring(field)
    nodes = sorted(poly.roots(multiplicities=False), key=lambda s: coordinates(s, 2))
    twist = next(field.gen()+c for c in range(Q) if not (field.gen()+c).is_square())
    curves = [short_model(j, twist) for j in nodes]
    operators = {str(L): [] for L in primes}
    operators['F'] = []
    for j, E in zip(nodes, curves):
        for L in primes:
            images = []
            for phi in E.isogenies_prime_degree(L):
                target = nodes.index(phi.codomain().j_invariant())
                iso = phi.codomain().isomorphism_to(curves[target])
                xmap = (iso*phi).x_rational_map()
                images.append((target, coordinates(phi.kernel_polynomial()[0], 2), xmap))
            assert len(images) == L+1
            # Break ties by the whole x-map when endpoints and kernel constants coincide.
            images.sort(key=lambda t: (t[0], t[1], tuple(coordinates(c, 2) for c in t[2].numerator().list())))
            operators[str(L)].append([(t, f) for t, _, f in images])
        target = nodes.index(j**Q)
        conjugate = EllipticCurve(field, [E.a4()**Q, E.a6()**Q])
        operators['F'].append([(target, conjugate.isomorphism_to(curves[target]).x_rational_map())])
    return nodes, curves, operators


def compute(extra_prime):
    F = GF(Q)
    x = PolynomialRing(F, 'x').gen()
    base = F.extension(x**2-2, 't')
    nodes, curves, maps = geometry(base, (extra_prime,) if extra_prime else (3,5))
    ops = {op: [[{'target': v} for v, _ in row] for row in rows] for op, rows in maps.items()}
    fields = {}
    bases = {}
    for modulus, d in [(16, 4), (47, 23)]:
        field = fixed_field(F, 2*d)
        t = canonical_sign(field(2).sqrt())
        def embed(z):
            return z.polynomial()(t)
        charts = [TorsionChart(E, embed, modulus, d, i) for i, E in enumerate(curves)]
        fields[str(modulus)] = list(map(int, field.modulus().list()))
        bases[str(modulus)] = [[coordinates(P[0], 2*d) for P in (ch.P, ch.R, ch.P+ch.R)] for ch in charts]
        for name, rows in maps.items():
            for i, row in enumerate(rows):
                for entry, (j, xmap) in zip(ops[name][i], row):
                    entry[str(modulus)] = charts[i].transport(charts[j], xmap, name == 'F')
    if extra_prime:
        raw = Path(__file__).with_suffix('.json').read_bytes()
        baseline = json.loads(raw)
        encoded_bases = json.loads(json.dumps(bases))
        assert encoded_bases == baseline['basis_x_coordinates_P_R_P_plus_R']
        assert baseline['nodes'] == [list(coordinates(j,2)) for j in nodes]
        name = str(extra_prime)
        combined = dict(baseline['operators'], **{name:ops[name]})
        verify_compositions(combined)
        return {'baseline_sha256':sha256(raw).hexdigest(), 'operators':{name:ops[name]}}
    verify_compositions(ops)
    return {'q': Q, 'nodes': [coordinates(j, 2) for j in nodes], 'field_moduli': fields,
            'basis_x_coordinates_P_R_P_plus_R': bases, 'operators': ops}


def composite(ops, start, word):
    count = Counter()
    def visit(i, k, m16, m47):
        if k == len(word):
            count[(i, m16, m47)] += 1
            return
        for edge in ops[word[k]][i]:
            visit(edge['target'], k+1, product(edge['16'], m16, 16), product(edge['47'], m47, 47))
    visit(start, 0, (1,0,0,1), (1,0,0,1))
    return count


def verify_compositions(ops):
    identity = (1,0,0,1)
    for i in range(29):
        assert composite(ops, i, ['F', 'F']) == Counter({(i, identity, identity): 1})
        primes = [L for L in ops if L != 'F']
        for L in primes:
            assert composite(ops, i, ['F', L]) == composite(ops, i, [L, 'F'])
            for edge in ops[L][i]:
                duals = [e for e in ops[L][edge['target']] if e['target'] == i
                         and all(product(e[str(n)], edge[str(n)], n) == identity for n in (16,47))]
                assert len(duals) == 1
        for k,L in enumerate(primes):
            for other in primes[:k]:
                assert composite(ops, i, [L,other]) == composite(ops, i, [other,L])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    parser.add_argument('--extra-prime', type=int, choices=(19,))
    args = parser.parse_args()
    result = (json.dumps(compute(args.extra_prime), sort_keys=True, separators=(',', ':'))+'\n').encode()
    path = Path(__file__).with_suffix('.json')
    if args.extra_prime:
        path = path.with_stem(f'{path.stem}_{args.extra_prime}')
    if args.check:
        if result != path.read_bytes():
            raise ValueError('Marked transport certificate differs from replay')
        print('Marked transport certificate verified')
    else:
        path.write_bytes(result)


if __name__ == '__main__':
    main()
