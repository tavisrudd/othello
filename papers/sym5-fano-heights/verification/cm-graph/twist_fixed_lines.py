"""Evaluate the symmetric-fifth graph on the marked root at s=9, with s=3 as control."""
import json
from collections import Counter
from pathlib import Path
from runpy import run_path
import sys

from sage.all import EllipticCurve, GF, PolynomialRing, QQ, matrix, vector

from conjugate_pair import coefficients
from source_orbits import edge_image

HERE = Path(__file__).resolve().parent
SEED = HERE
sys.path.insert(0, str(SEED))
import fixed_lines


def descended_basis(g, p):
    """A basis of the marked hyperplane on which g times Frobenius fixes each vector."""
    degree = next(n for n in (1, 2, 3, 5) if all(iterate(g, i, n) == i for i in range(6)))
    field = GF(p**degree, name="a") if degree > 1 else GF(p)
    rows = []
    seen = set()
    for start in range(6):
        if start in seen:
            continue
        cycle = [start]
        while g[cycle[-1]] != start:
            cycle.append(g[cycle[-1]])
        seen.update(cycle)
        for j in range(len(cycle)):
            entry = field.gen()**j
            row = [field.zero()] * 6
            for i in cycle:
                row[i] = entry
                entry = entry**p
            rows.append(row)
    sums = matrix(GF(p), 1, 6, [int(sum(row)) for row in rows])
    basis = sums.right_kernel_matrix().change_ring(field) * matrix(field, rows)
    assert basis.rank() == 5 and all(sum(row) == 0 for row in basis)
    assert all(row[g[i]] == row[i]**p for row in basis for i in range(6))
    return degree, basis


def iterate(g, i, n):
    for _ in range(n):
        i = g[i]
    return i


def cubic_coefficients(basis, t, triples):
    ring = PolynomialRing(basis.base_ring(), names=("x0", "x1", "x2", "x3", "x4"))
    coords = vector(ring, ring.gens()) * basis
    cubic = sum(x**3 for x in coords) + t * sum(coords[i]*coords[j]*coords[k]
                                                 for i, j, k in triples)
    p = basis.base_ring().characteristic()
    assert all(c**p == c for c in cubic.coefficients())
    return [(tuple(exp), int(c)) for exp, c in cubic.dict().items()]


def edge_forms(row, t):
    a, b = (row[0]+row[1])/2, (row[2]+row[3])/2
    return [t*a+(t+3)*b, -(t+3)*a-3*b, t*(row[0]-row[1])/2,
            (row[2]-row[3])/2, (row[4]-row[5])/2]


def incidence_sum(first, second, model, chart):
    """Intersect a projective line with Q²=VW, including tangencies and infinity."""
    v, w, q, y, h = first
    V, W, Q, Y, H = second
    if v*W == V*w and v*Q == V*q and w*Q == W*q:
        return None
    linear = 2*q*Q-v*W-V*w
    constant, leading = q*q-v*w, Q*Q-V*W
    roots = []
    if leading:
        # The working field is quadratic over the field of definition of the line.
        delta = (linear**2-4*leading*constant).sqrt()
        roots = [(1, (-linear+delta)/(2*leading)), (1, (-linear-delta)/(2*leading))]
    elif linear:
        roots = [(0, 1), (1, -constant/linear)]
    else:
        assert constant
        roots = [(0, 1), (0, 1)]

    x_slope, x_const, y_scale = chart
    result = model(0)
    for a, b in roots:
        vw, ww, qw = a*v+b*V, a*w+b*W, a*q+b*Q
        assert qw*qw == vw*ww
        if ww:
            r = ((a*h+b*H)+(qw/ww)*(a*y+b*Y))/ww
            result += model(x_slope*vw/ww+x_const, y_scale*r)
    return result


def edge_coordinates(line, markings, model, chart):
    """Use every available unoriented edge; every extra edge must agree with the star."""
    edges = {}
    for i, j, forms in markings:
        pair = line * forms
        value = incidence_sum(*pair.rows(), model, chart)
        if value is not None:
            edges[i, j] = value
    offsets = {5: model(0)}
    for _ in range(5):
        for (i, j), value in edges.items():
            if j in offsets and i not in offsets:
                offsets[i] = offsets[j]+value
            if i in offsets and j not in offsets:
                offsets[j] = offsets[i]-value
    assert len(offsets) == 6
    assert all(offsets[i]-offsets[j] == value for (i, j), value in edges.items())
    return [offsets[i] for i in range(5)]


def quotient_chart(s, divisor):
    v = PolynomialRing(s.parent(), "v").gen()
    t = 6/(s-1)
    m = t*t+3*t+9
    a, b = (-3*v-t-3)/m, ((t+3)*v+t)/m
    f = -t*(a**3+a*a*b-2*a*b*b-b**3)+3*a*b*(a+b)-(3*a-t*b)*v/t**2
    assert f.degree() == 3 and f.discriminant() and f[0]
    scale = 18*(s*s+3)/(s-1)/divisor
    return scale**2*f[3], scale**2*f[2]/3, scale**3*f[3]
