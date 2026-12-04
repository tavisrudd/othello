"""Recover a linear icosahedral reference by theta incidence on Fano differences."""

import sys
from lifts import (
    TAU,
    T,
    W_MARKING,
    acb,
    build,
    char_at_origin,
    ctx,
    data,
    elliptic_log,
    group_coords,
    hermite_normal_form,
    np,
    sp,
    theta_abs,
)
from surface_sampler import _draw_graph, _edge_stars, _Differential, _CHART, graph_lines
from sympy.polys.matrices import DomainMatrix
from sympy.polys.matrices.normalforms import smith_normal_decomp
from sympy import ZZ

ORDER = np.array([0, 1, 2, 4, 5, 3])  # standard labels as indices in Paper B
GENS = [np.array([0, 2, 3, 4, 5, 1]), np.array([1, 0, 5, 3, 4, 2])]


def directed_stars(record, g=None):
    s, base, graph, gradient = record
    frame = None if g is None else ORDER[g][np.argsort(ORDER)]
    if s == W_MARKING:
        pts, _ = _edge_stars(base, graph, gradient, s, 1, frame)
        v = np.array([elliptic_log(x, y) for x, y in pts] + [0j])
    else:
        # Raw edges are sufficient. Their fixed base points cancel in all differences.
        marking = _CHART["K"].unit
        par = _CHART["K"].convert(6) / (marking - _CHART["K"].one)
        a, b = base
        c, d, e, f = graph
        first = [_Differential(x) for x in (1, 0, a, c, e)]
        second = [_Differential(x) for x in (0, 1, b, d, f)]
        vals = []
        for perm in _CHART["PERMUTATIONS"]:
            order = perm if frame is None else frame[list(perm)]
            x, y = _CHART["elliptic_edge"](
                (first, second), par, marking, order, "z complex star"
            )
            vals.append(zlog(x.value, y.value))
        v = np.array(vals + [0j])
    return v[ORDER[:5]] - v[ORDER[5]]


def zlog(x, y):
    # Short model R_z at z=-11. The root period lattice has ratio 3*tau.
    z = -11
    d = z - 5
    A = -27 * d * d * (z + 3) * (z + 27)
    B = 54 * d**3 * (z + 27) * (z * z + 18 * z - 27)
    t = acb(3 * TAU)
    g2, g3 = map(complex, t.elliptic_invariants())
    omega = np.sqrt(g3 * A / (g2 * B))
    assert abs(omega**4 * A / g2 + 0.25) < 1e-10
    u = acb(omega**2 * x).elliptic_inv_p(t)
    eps = 1e-9
    deriv = complex(((u + eps).elliptic_p(t) - (u - eps).elliptic_p(t)) / (2 * eps))
    goal = 2 * y * omega**3
    if abs(deriv - goal) > abs(deriv + goal):
        u, deriv = -u, -deriv
    assert abs(deriv - goal) < 1e-4 * max(1, abs(goal))
    return complex(u)


def action(mapping):
    v = np.vstack([np.eye(5, dtype=int), np.zeros(5, dtype=int)])
    return sp.Matrix(v[mapping[:5]] - v[mapping[5]])


def one_lift(z, t, reps, a, b, difference):
    lifts = (difference + reps) @ t.T
    vals = theta_abs(z, lifts, a, b)
    i, j = np.argsort(vals)[:2]
    if vals[i] > 1e-6 or vals[j] < 1e-7:
        raise ValueError(f"unresolved theta lift: norm {vals[i]} runner-up {vals[j]}")
    x, y = group_coords(z, lifts[i])
    return x + z @ y, float(vals[i]), float(vals[j])


def produce(n, out, source="w", holdout=None):
    ctx.dps = 35
    reciprocal = source == "w"
    root_tau = TAU if reciprocal else 3 * TAU
    sheet = 2 if reciprocal else 1
    z, t, reps = data(sheet, source)
    a, b = char_at_origin(z)
    rng = np.random.default_rng(133904)
    records = []
    for _ in range(n):
        if reciprocal:
            records.append(_draw_graph(W_MARKING, rng, False))
        else:
            s = np.sqrt(-11 + 0j)
            f = rng.standard_normal(3) + 1j * rng.standard_normal(3)
            base = f[:2] / f[2]
            roots, grad = graph_lines(base, s)
            k = rng.integers(len(roots))
            records.append((s, base, roots[k], grad[k]))
    stars = np.stack([directed_stars(record) for record in records])
    points = [np.zeros(5, dtype=complex)]
    errors = []
    for star in stars[1:]:
        point, e, gap = one_lift(z, t, reps, a, b, star - stars[0])
        points.append(point)
        errors.append((e, gap))
    print(
        "lift max residual/min runner-up",
        max(e for e, g in errors),
        min(g for e, g in errors),
        flush=True,
    )
    # Use a short integral basis in the root period space for the affine equations.
    basis = build(
        (T * T).applyfunc(lambda x: x % 2) if sheet == 2 else T,
        "b" if reciprocal else "a",
    )
    mat = sp.diag(*(([2] * 5 + [6] * 5) if reciprocal else ([6] * 5 + [2] * 5))) * basis
    h = hermite_normal_form(mat.applyfunc(sp.Integer))
    hp = np.asarray(h, dtype=float)
    physical = hp[:5, :] + root_tau * hp[5:, :]
    periods = t @ physical
    real_periods = np.vstack((periods.real, periods.imag))
    group = []
    deltas = []
    for g in GENS:
        transformed = [directed_stars(record, g) for record in records[:2]]
        linear = action(g)
        check = (
            transformed[1]
            - transformed[0]
            - np.asarray(linear, dtype=float) @ (stars[1] - stars[0])
        )
        coords = check.imag / root_tau.imag
        assert (
            max(
                np.abs(coords - np.rint(coords)).max(),
                np.abs(
                    check.real
                    - root_tau.real * coords
                    - np.rint(check.real - root_tau.real * coords)
                ).max(),
            )
            < 1e-6
        )
        # Use an independent common line to avoid the special (gℓ,ℓ) divisor.
        diff, _, _ = one_lift(z, t, reps, a, b, transformed[0] - stars[1])
        offset = diff + points[1]
        deltas.append(np.linalg.solve(real_periods, np.r_[offset.real, offset.imag]))
        integer = h.inv() * sp.diag(linear, linear) * h
        assert all(x.q == 1 for x in integer)
        group.append(integer - sp.eye(10))
    C = sp.Matrix.vstack(*group)
    D, U, V = (
        p.to_Matrix()
        for p in smith_normal_decomp(
            DomainMatrix.from_Matrix(C.applyfunc(sp.Integer)).convert_to(ZZ)
        )
    )
    assert U * C * V == D
    d = np.diag(np.array(D[:10, :10], dtype=int))
    assert abs(d.prod()) == 3
    rhs = np.array(U, dtype=float) @ np.concatenate(deltas)
    print(
        "Smith invariants",
        d,
        "left transform max",
        max(abs(int(c)) for c in U),
        flush=True,
    )
    if abs(rhs[10:] - np.rint(rhs[10:])).max() > 1e-5:
        raise ValueError("group displacements violate the torus cocycle")
    center = np.array(V, dtype=float) @ ((np.remainder(rhs[:10] + 0.5, 1) - 0.5) / d)
    residual = np.array(C, dtype=float) @ center - np.concatenate(deltas)
    print(
        "center equivariance max error",
        max(abs(residual - np.rint(residual))),
        flush=True,
    )
    assert max(abs(residual - np.rint(residual))) < 1e-6
    coords = np.stack(points) + periods @ center
    x, y = group_coords(z, coords)
    points = x + y @ z.T
    np.savez(
        out, Z=z, points=points if holdout is None else points[:29], a=a / 2, b=b / 2
    )
    if holdout is not None:
        np.savez(holdout, Z=z, points=points[29:], a=a / 2, b=b / 2)
    return points


if __name__ == "__main__":
    produce(
        int(sys.argv[1]),
        sys.argv[2],
        sys.argv[3],
        sys.argv[4] if len(sys.argv) > 4 else None,
    )
