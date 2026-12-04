#!/usr/bin/env python3
"""Check theta-group descent for both exotic gluing sheets over characteristic 31."""

import argparse
import ast
from itertools import product
from pathlib import Path
from flint import fmpz_mod_poly_ctx, fq_default_ctx
import sympy as s

P = 31
FIELD = fq_default_ctx(
    modulus=fmpz_mod_poly_ctx(P)([3, 12, 25, 9, 2, 28, 14, 4, 0, 0, 0, 0, 1]),
    var="a",
)
A_GEN = FIELD.gen()
ZERO = (0,) * 10
COLUMN_COUNT = 71


def point_key(point):
    return () if point is None else tuple(tuple(int(c) for c in t.to_list()) for t in point)


class Curve:
    def __init__(self, a, b):
        self.a = FIELD(a)
        self.b = FIELD(b)

    def neg(self, point):
        return None if point is None else (point[0], -point[1])

    def add(self, left, right):
        if left is None:
            return right
        if right is None:
            return left
        x, y = left
        xx, yy = right
        if x == xx:
            if y + yy == 0:
                return None
            slope = (3*x*x + self.a) / (2*y)
        else:
            slope = (yy-y) / (xx-x)
        x_new = slope*slope-x-xx
        return x_new, slope*(x-x_new)-y

    def mul(self, n, point):
        if n < 0:
            return self.mul(-n, self.neg(point))
        total = None
        while n:
            if n & 1:
                total = self.add(total, point)
            point = self.add(point, point)
            n >>= 1
        return total

    def on_curve(self, point):
        if point is not None:
            x, y = point
            assert y*y == x*x*x + self.a*x + self.b

    def g(self, left, right, at):
        """Miller line over vertical line, evaluated away from their zeros."""
        if left is None:
            return FIELD.one(), right
        if right is None:
            return FIELD.one(), left
        x, y = left
        xx, yy = right
        a, b = at
        if x == xx and y + yy == 0:
            return a-x, None
        if x == xx:
            slope = (3*x*x + self.a) / (2*y)
        else:
            slope = (yy-y) / (xx-x)
        total = slope*slope-x-xx
        return (b-y-slope*(a-x))/(a-total), (total, slope*(x-total)-y)

    def miller(self, t, n, at):
        """Function of divisor n[t]-n[O] for n-torsion t."""
        if t is None:
            return FIELD.one()
        current = t
        value = FIELD.one()
        for bit in bin(n)[3:]:
            power, current = self.g(current, current, at)
            value = value*value*power
            if bit == "1":
                power, current = self.g(current, t, at)
                value *= power
        assert current is None
        return value


def elliptic_data(mark):
    z = mark*mark % P
    d = z-5
    root = Curve(-27*d*d*(z+3)*(z+27), 54*d**3*(z+27)*(z*z+18*z-27))
    axis = Curve(-27*d*d*(z+27)*(z+243), 54*d**3*(z+27)*(z*z-486*z-19683))
    r = FIELD(3*d*(z+27))
    derivative = 3*r*r + root.a
    value = r*r*r + root.a*r + root.b

    def phi(point):
        if point is None:
            return None
        x, y = point
        if x == r:
            return None
        delta = x-r
        image = (
            x + 2*derivative/delta + 4*value/delta**2,
            y*(1-2*derivative/delta**2-8*value/delta**3),
        )
        axis.on_curve(image)
        return image

    return root, axis, phi


def torsion_basis(curve):
    traces = [2, -5]
    for _ in range(2, 13):
        traces.append(-5*traces[-1]-31*traces[-2])
    N = P**12+1-traces[-1]
    assert N % 128 == 64
    basis = []
    for i in range(1, 256):
        # Fixed ordered candidate list, in the explicit extension basis.
        x = A_GEN**i + (i % P)
        rhs = x*x*x + curve.a*x + curve.b
        if not rhs.is_square():
            continue
        point = curve.mul(N//64, (x, rhs.sqrt()))
        assert curve.mul(8, point) is None
        if curve.mul(4, point) is None:
            continue
        if not basis:
            basis.append(point)
        elif curve.mul(4, point) != curve.mul(4, basis[0]):
            return (*basis, point)
    raise ValueError("did not find independent 8-torsion points")


def add_vector(left, right):
    return tuple((a+b) % 8 for a, b in zip(left, right))


def scale_vector(value, vector):
    return tuple((value*a) % 8 for a in vector)


def enlarge(elements, generator, order):
    return {
        add_vector(point, scale_vector(i, generator)): (*coordinates, i)
        for point, coordinates in elements.items()
        for i in range(order)
    }


def kernel(sheet):
    W = s.Matrix([[1,0,1,1,1], [-1,0,1,1,1], [0,1,1,-1,1],
                  [0,-1,1,-1,1], [0,0,2,0,0]])
    source = s.diag(W*s.diag(*([s.Rational(1, 3)]*4), 1), W)
    H = s.ones(5, 4)
    for i in range(4):
        H[i, i] += 1
    graph = s.Matrix([[1,1,1,0],[0,0,1,1],[1,0,1,1],[1,1,0,0]])
    if sheet == 2:
        graph = (graph*graph).applyfunc(lambda value: value % 2)
    groups = [s.eye(10), s.Matrix.vstack(H/2, H*graph/2),
              s.Matrix.vstack(H/3, s.zeros(5, 4))]
    raw = source.inv()*s.Matrix.hstack(*groups)*8
    assert all(value.q == 1 for value in raw)
    elements = {ZERO: ()}
    for column in range(raw.cols):
        g = tuple(int(value) % 8 for value in raw[:, column])
        elements = enlarge(elements, g, 8)
    assert len(elements) == 4096
    coordinates = {ZERO: ()}
    basis = []
    orders = []
    candidates = sorted(elements)
    for order in (8, 4, 2):
        for g in candidates:
            if scale_vector(order, g) == ZERO and scale_vector(order//2, g) not in coordinates:
                coordinates = enlarge(coordinates, g, order)
                basis.append(g)
                orders.append(order)
    assert len(coordinates) == 4096
    verify_kernel_action(source,basis,coordinates)
    return basis, orders, coordinates


def verify_kernel_action(source,basis,coordinates):
    generators = [s.Matrix(k) for k in basis]
    generators.extend(8*s.eye(10)[:,i] for i in range(10))
    inverse = source.inv()
    for permutation in a5_permutations():
        matrix = s.zeros(5)
        for i,j in enumerate(permutation[:5]):
            if j == 5:
                matrix[:,i] = -s.ones(5,1)
            else:
                matrix[j,i] = 1
        action = inverse*s.diag(matrix,matrix)*source
        for point in generators:
            image = action*point
            assert all(value.q == 1 for value in image)
            assert tuple(int(value) % 8 for value in image) in coordinates


def powers8(curve, a, b):
    entries = {
        (i,j): curve.add(curve.mul(i,a),curve.mul(j,b))
        for i,j in product(range(8), repeat=2)
    }
    assert len({point_key(v) for v in entries.values()}) == 64
    return entries


def field_frobenius(point):
    return None if point is None else tuple(c**P for c in point)


def check_source(source, mark, samples, orbit_samples, limit, row_file, selection, ambient):
    root, axis, phi = elliptic_data(mark)
    curve = [root]*4+[axis]
    a,b = torsion_basis(root)
    ell_root = powers8(root, a, b)
    # Under the dual isogeny a_E maps to 3*a_R and b_E to b_R.
    ell_axis = powers8(axis, phi(a), phi(root.mul(3, b)))
    table = [ell_root]*4+[ell_axis]
    maps = []
    for entries in table:
        inverse = {point_key(point): index for index,point in entries.items()}
        maps.append({index: inverse[point_key(field_frobenius(point))]
                     for index,point in entries.items()})

    def frobenius(vector):
        pairs = [maps[i][vector[i],vector[i+5]] for i in range(5)]
        return tuple(x for x,y in pairs) + tuple(y for x,y in pairs)

    def decode(vector):
        return tuple(table[i][vector[i], vector[i+5]] for i in range(5))

    def translate(point, vector):
        return tuple(c.add(t, q) for c,t,q in zip(curve, point, decode(vector)))

    points = tuple(tuple(FIELD(c) for c in point) for point in samples)
    for c, point in zip(curve, points):
        c.on_curve(point)

    for sheet in ((1, 2) if selection is None else (selection,)):
        basis, orders, coordinates = kernel(sheet)
        assert set(map(frobenius, coordinates)) == coordinates.keys()
        # Verify Frob-31 is a permutation of K. Its dual acts on K characters.
        coboundary = {
            add_vector(frobenius(k), scale_vector(-P, k)): k for k in coordinates
        }
        assert len(coboundary) == 4096
        # For actual K, q*pi_A is zero. Check on independent generators.
        W = [[1,0,1,1,1], [-1,0,1,1,1], [0,1,1,-1,1],
             [0,-1,1,-1,1], [0,0,2,0,0]]
        for k in basis:
            dual = list(decode(k))[:4] + [ell_root[3*k[4] % 8,k[9]]]
            for row in W:
                value = None
                for coefficient, t in zip(row, dual):
                    value = root.add(value, root.mul(2*coefficient,t))
                assert value is None
        print(f"{source} sheet={sheet}: kernel={len(coordinates)} orders={orders} "
              f"frobenius-coboundary={len(coboundary)}")
        normalizations = check_splitting(curve, points, basis, orders, coordinates,
                                        coboundary, frobenius, decode, translate, source, sheet)
        if orbit_samples:
            reynolds_rows(source, sheet, curve, phi, table, normalizations, frobenius,
                          points, orbit_samples, limit, row_file, ambient)


def check_splitting(curves, point, basis, orders, coordinates, coboundary,
                    frobenius, decode, translate, source, sheet):
    degrees = [4,4,4,8,8]

    def multiplier(k, at):
        return product_field(
            c.miller(c.neg(t), d, p)
            for c,t,d,p in zip(curves, decode(k), degrees, at)
        )

    def scalar_power(k, order, at):
        return product_field(multiplier(k, translate(at, scale_vector(i,k)))
                             for i in range(order))

    scales = []
    second = tuple(c.mul(2,p) for c,p in zip(curves,point))
    for k,n in zip(basis,orders):
        power = scalar_power(k,n,point)
        assert scalar_power(k,n,second) == power
        scale = power.inverse()
        steps = n
        while steps > 1:
            scale = scale.sqrt()
            steps //= 2
        assert scale**n * power == 1
        scales.append(scale)

    def action(exponents, at, scales):
        scalar = FIELD.one()
        for k, exponent, scale in zip(basis, exponents, scales):
            for _ in range(exponent):
                scalar *= scale*multiplier(k, at)
                at = translate(at,k)
        return scalar

    for i,k in enumerate(basis):
        for h in basis[:i]:
            assert (multiplier(k,point)*multiplier(h,translate(point,k))
                    == multiplier(h,point)*multiplier(k,translate(point,h)))
    alpha = []
    for k,scale in zip(basis,scales):
        image = frobenius(k)
        phase = scale**P * multiplier(image,point) / action(coordinates[image],point,scales)
        assert phase**8 == 1
        alpha.append(phase)
    correction = [
        product_field(phase**e for phase,e in zip(alpha,coordinates[coboundary[k]]))
        for k in basis
    ]
    scales = [scale*change for scale,change in zip(scales,correction)]
    for k,n,scale in zip(basis,orders,scales):
        image = frobenius(k)
        assert scale**n * scalar_power(k,n,point) == 1
        for at in (point,second):
            assert scale**P * multiplier(image,at) == action(coordinates[image],at,scales)

    # Recover the character normalization of each raw product multiplier.
    normalizations = {}

    def evaluate(index, k, at, scalar):
        if index == len(basis):
            normalizations[k] = scalar / multiplier(k, point)
            return
        step = basis[index]
        scale = scales[index]
        for power in range(orders[index]):
            evaluate(index+1, k, at, scalar)
            if power < orders[index]-1:
                scalar *= scale*multiplier(step, at)
                at = translate(at,step)
                k = add_vector(k,step)

    evaluate(0, ZERO, point, FIELD.one())
    assert len(normalizations) == 4096
    return normalizations


def product_field(values):
    total = FIELD.one()
    for value in values:
        total *= value
    return total


def product_projector(curves, table, normalizations, frobenius, use_orbits=True):
    remaining = set(normalizations)
    labels = []
    weights = []
    while remaining:
        k = min(remaining)
        orbit = {k}
        image = frobenius(k) if use_orbits else k
        while image != k:
            orbit.add(image)
            image = frobenius(image)
        remaining.difference_update(orbit)
        labels.append(k)
        scale = FIELD(len(orbit)) / 12
        weights.append((scale*normalizations[k], scale*normalizations[k]**3))
    factor_indices = tuple(tuple((k[i],k[i+5]) for i in range(5)) for k in labels)
    degrees = [4,4,4,8,8]
    used = [sorted({entry[i] for entry in factor_indices}) for i in range(5)]

    def project(point, principal_only=False):
        factors = []
        for i,(curve, p, d) in enumerate(zip(curves,point,degrees)):
            values = {}
            for index in used[i]:
                t = table[i][index]
                if p is None:
                    if t is None:
                        values[index] = None
                        continue
                    # The even degree makes the Miller leading coefficient one.
                    multiplier = FIELD.one()
                else:
                    multiplier = curve.miller(curve.neg(t),d,p)
                target = curve.add(p,t)
                assert target is not None
                values[index] = multiplier, target
            factors.append(values)
        theta = [FIELD.zero() for _ in range(11)]
        trial = [FIELD.zero() for _ in range(COLUMN_COUNT)]
        for indices,(principal_weight,level3_weight) in zip(factor_indices,weights):
            values = [factor[i] for factor,i in zip(factors,indices)]
            if any(entry is None for entry in values):
                continue
            mont = product_field(entry[0] for entry in values)
            coords = [entry[1] for entry in values]
            c = principal_weight*mont
            theta[0] += c
            for i,(x,y) in enumerate(coords):
                theta[i+1] += c*x
                theta[i+6] += c*y
            if not principal_only:
                q = level3_weight * mont**3
                trial[0] += q
                for i,(x,y) in enumerate(coords):
                    trial[i+1] += q*x
                    trial[i+6] += q*y
                    trial[i+11] += q*x*x
                    trial[i+16] += q*x*y
                i = 21
                for a in range(5):
                    for b in range(a):
                        trial[i] += q*coords[a][0]*coords[b][0]
                        i += 1
                for a in range(5):
                    x,y = coords[a]
                    x_square = x*x
                    trial[31+a] += q*x_square*x
                    trial[36+a] += q*x_square*y
                i = 41
                for a in range(5):
                    for b in range(a):
                        trial[i] += q*coords[a][1]*coords[b][1]
                        i += 1
                for a in range(5):
                    for b in range(5):
                        if a != b:
                            trial[i] += q*coords[a][0]*coords[b][1]
                            i += 1
                assert i == COLUMN_COUNT
        return [FIELD(value.trace()) for value in theta], [FIELD(value.trace()) for value in trial]

    return project


def a5_permutations():
    labels = [5,0,1,2,3,4]
    permutations = set()
    for a,b,c,d in product(range(5), repeat=4):
        if (a*d-b*c) % 5 != 1:
            continue
        permutation = []
        for q in labels:
            x,y = (1,0) if q == 5 else (q,1)
            denominator = (c*x+d*y) % 5
            modulus = (a*x+b*y)*pow(denominator,3,5) % 5 if denominator else 5
            permutation.append(labels.index(modulus))
        permutations.add(tuple(permutation))
    assert len(permutations) == 60
    return sorted(permutations)


def reynolds_rows(source, sheet, curves, phi, table, normalizations, frobenius,
                  reference_point, orbit_samples, limit, row_file, ambient):
    project = product_projector(curves,table,normalizations,frobenius)
    theta_reference,trial_reference = project(reference_point)
    exhaustive = product_projector(curves,table,normalizations,frobenius,use_orbits=False)
    assert exhaustive(reference_point) == (theta_reference,trial_reference)
    usable = [i for i,value in enumerate(theta_reference) if value != 0]
    if not usable:
        generic_point = tuple(curve.mul(2,p) for curve,p in zip(curves,reference_point))
        theta_reference,_ = project(generic_point,principal_only=True)
        usable = [i for i,value in enumerate(theta_reference) if value != 0]
    assert usable
    theta_index = usable[0]
    W = s.Matrix([[1,0,1,1,1],[-1,0,1,1,1],[0,1,1,-1,1],
                  [0,-1,1,-1,1],[0,0,2,0,0]])
    inverse = (2*W).inv_mod(37)
    root = curves[0]
    permutations = a5_permutations()
    kept = []
    off_points = []
    distinct_points = set()
    sample_list = list(enumerate(orbit_samples[:limit]))
    if orbit_samples:
        ints = [(7,11,17,25,28), (7,15,22,25,1), (3,9,11,24,32),
                (22,18,6,31,9), (29,23,13,7,5), (19,13,30,4,28)]
        known = next((FIELD(x),FIELD(y)) for x,y in orbit_samples[0] if x != -1)
        for j, tup in enumerate(ints[:ambient]):
            points = [root.mul(n,known) for n in tup]
            sample_list.append((-j-1, [tuple(int(c.to_list()[0]) for c in point)
                                      for point in points]))
    for sample_index, sample in sample_list:
        paper = [None if x == -1 else (FIELD(x),FIELD(y)) for x,y in sample]+[None]
        # The edge marking and the six-axis graph omit different fixed labels.
        base = root.neg(paper[3])
        star = [root.add(paper[i],base) for i in (0,1,2,4,5)]+[None]
        higher = [FIELD.zero() for _ in range(COLUMN_COUNT)]
        valid = True
        for g in permutations:
            invbase = root.neg(star[g[5]])
            q_value = [root.add(star[g[i]],invbase) for i in range(5)]
            lifted = []
            for i in range(5):
                point = None
                for j in range(5):
                    point = root.add(point,root.mul(int(inverse[i,j]),q_value[j]))
                lifted.append(point)
            lifted[4] = phi(root.mul(25,lifted[4]))
            th,proj = project(lifted)
            if th[theta_index] == 0:
                valid = False
                break
            weight = th[theta_index]**-3
            for i,value in enumerate(proj):
                higher[i] += weight*value
        if valid:
            assert all(value**P == value for value in higher)
            vals = [int(value.to_list()[0]) for value in higher]
            distinct_points.add(tuple(vals))
            kept.append(vals)
            if sample_index >= 0:
                print(f"{source} sheet={sheet}: kept={len(kept)} sample={sample_index}", flush=True)
            else:
                kept.pop()
                off_points.append(vals)
                print(f"{source} sheet={sheet}: ambient sample={sample_index}", flush=True)
    print(f"{source} sheet={sheet}: valid={len(kept)} distinct rows={len(distinct_points)} "
          f"theta-index={theta_index}", flush=True)
    if row_file is not None:
        with row_file.open("a") as out:
            print(source, sheet, len(kept), COLUMN_COUNT, file=out)
            for row in kept:
                print(*row,file=out)
            print(source+"-ambient", sheet, len(kept)+len(off_points), COLUMN_COUNT, file=out)
            for row in (*kept,*off_points):
                print(*row,file=out)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--samples", type=Path)
    parser.add_argument("--limit", type=int, default=20)
    parser.add_argument("--rows", type=Path)
    parser.add_argument("--source", choices=["z","w"])
    parser.add_argument("--sheet",type=int,choices=[1,2])
    parser.add_argument("--ambient",type=int,choices=range(7),default=6)
    args = parser.parse_args()
    samples = {12: [],10: []}
    if args.samples is not None:
        for line in args.samples.read_text().splitlines():
            if line.startswith(("sample 12 ", "sample 10 ")):
                _, mark, coordinates = line.split(maxsplit=2)
                samples[int(mark)].append(ast.literal_eval(coordinates))
    if args.rows is not None:
        args.rows.write_text("")
    if args.source in (None,"z"):
        check_source("z", 12, [(29,17),(18,2),(29,17),(1,10),(5,13)],
                     samples[12], args.limit, args.rows,args.sheet,args.ambient)
    if args.source in (None,"w"):
        check_source("w", 10, [(19,26),(26,11),(19,26),(21,16),(7,14)],
                     samples[10], args.limit, args.rows,args.sheet,args.ambient)
