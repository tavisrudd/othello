"""Numerical recovery of complex Fano differences from the star isogeny."""

from functools import lru_cache
import itertools
import os
import sys
from pathlib import Path

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np

os.environ["SYMPY_GROUND_TYPES"] = "python"
import sympy as sp
from flint import acb, ctx
from sympy.matrices.normalforms import hermite_normal_form

CARD = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(CARD / "stage4e-pilot"), str(CARD / "height-integrals")]
from lattice import build, T
from denominator import TAU
from surface_sampler import W_MARKING, sample_surface


def reduce_with_map(z, pilot_order=False):
    t = np.eye(5, dtype=complex)
    z = z.copy()
    seen = set()
    for _ in range(500):
        key = np.round(z, 8).tobytes()
        if key in seen:
            assert np.linalg.eigvalsh(z.imag)[0] > 0.09
            return z, t
        seen.add(key)
        changed = False
        for i, j in itertools.permutations(range(5), 2):
            r = z.imag[i, j] / z.imag[i, i]
            m = round(r) if pilot_order or abs(r) > 0.50000001 else 0
            if m:
                u = np.eye(5)
                u[i, j] = -m
                z, t = u.T @ z @ u, u.T @ t
                changed = True
        real = (
            np.rint(z.real)
            if pilot_order
            else np.where(abs(z.real) > 0.50000001, np.rint(z.real), 0)
        )
        real = np.triu(real) + np.triu(real, 1).T
        if np.any(real):
            z -= real
            changed = True
        for i in range(5):
            if abs(z[i, i]) >= 1 - 1e-10:
                continue
            d = z[i, i]
            v = np.eye(5, dtype=complex)
            v[:, i] = -z[:, i] / d
            v[i, i] = 1 / d
            w = z.copy()
            for j in range(5):
                for k in range(5):
                    if j != i and k != i:
                        w[j, k] = z[j, k] - z[j, i] * z[i, k] / d
            for j in range(5):
                if j != i:
                    w[i, j] = w[j, i] = z[i, j] / d
            w[i, i] = -1 / d
            z, t = w, v @ t
            changed = True
        if not changed:
            return z, t
    raise ArithmeticError("period reduction failed")


def elliptic_log(x, y):
    omega = 3.054069720935874910
    ctx.dps = 35
    t = acb(TAU)
    u = acb(omega**2 * (x - 1 / 3)).elliptic_inv_p(t)
    eps = 1e-9
    deriv = complex(((u + eps).elliptic_p(t) - (u - eps).elliptic_p(t)) / (2 * eps))
    goal = 2 * y * omega**3
    if abs(deriv - goal) > abs(deriv + goal):
        u, deriv = -u, -deriv
    if abs(deriv - goal) > 1e-4 * max(1, abs(goal)):
        raise ArithmeticError("elliptic uniformization failed")
    return complex(u)


def w_stars(n):
    rng = np.random.default_rng(133904)
    stars = []
    for _ in range(n):
        pts, _, _ = sample_surface(W_MARKING, rng)
        original = np.array([elliptic_log(x, y) for x, y in pts] + [0j])
        stars.append(original[[0, 1, 2, 4, 5]] - original[3])
    return np.array(stars)


def data(sheet, source="w"):
    graph = T if sheet == 1 else (T * T).applyfunc(lambda x: x % 2)
    reciprocal = source == "w"
    b = build(graph, "b" if reciprocal else "a")
    image = sp.diag(*(([2] * 5 + [6] * 5) if reciprocal else ([6] * 5 + [2] * 5))) * b
    root_tau = TAU if reciprocal else 3 * TAU
    axis_tau = 3 * TAU if reciprocal else TAU
    scale = 2 if reciprocal else 6
    assert all(x.q == 1 for x in image)
    hnf = hermite_normal_form(image.applyfunc(sp.Integer))
    reps = np.array(
        list(itertools.product(*(range(int(hnf[i, i])) for i in range(10))))
    )
    assert len(reps) == 192
    root_shifts = reps[:, :5] + root_tau * reps[:, 5:]
    b = np.array(b, dtype=float)
    p = b[:5, :] + axis_tau * b[5:, :]
    z, t = reduce_with_map(
        np.linalg.solve(p[:, :5], p[:, 5:]), not reciprocal and sheet == 1
    )
    to_j = t @ np.linalg.inv(p[:, :5]) / scale
    assert np.max(abs(z - z.T)) < 1e-12
    full_image = np.asarray(image, dtype=float)
    physical = full_image[:5, :] + root_tau * full_image[5:, :]
    rx, ry = group_coords(z, (to_j @ physical).T)
    assert max(abs(rx).max(), abs(ry).max()) < 1e-9
    return z, to_j, root_shifts


def char_at_origin(z):
    # Simultaneous gradient check for all odd characteristics in a reduced frame.
    binary = np.array(list(itertools.product(range(2), repeat=5)))
    ns = grid(8)
    q = np.einsum("ni,ij,nj->n", ns, z.imag, ns)
    ns = ns[q < 25]
    parity = (ns % 2) @ (2 ** np.arange(4, -1, -1))
    signs = (-1) ** (binary @ binary.T)
    gradients = []
    for i, a in enumerate(binary):
        v = ns + a / 2
        weights = np.exp(1j * np.pi * np.einsum("ni,ij,nj->n", v, z, v))
        g = np.zeros((32, 5), dtype=complex)
        np.add.at(g, parity, weights[:, None] * v)
        for j, d in enumerate(signs @ g):
            if a @ binary[j] % 2:
                gradients.append((np.linalg.norm(d), i, j))
    gradients.sort()
    small, a, b = gradients[0]
    assert small < 1e-8 and gradients[1][0] > 1e-5
    return binary[a], binary[b]


def group_coords(z, v):
    y = np.linalg.solve(z.imag, np.asarray(v).imag.T).T
    x = np.asarray(v).real - y @ z.real
    return x - np.rint(x), y - np.rint(y)


@lru_cache(None)
def grid(r):
    return np.indices((2 * r + 1,) * 5, dtype=np.int8).reshape(5, -1).T - r


def theta_abs(z, points, a, b, cutoff=28):
    x, y = group_coords(z, points)
    ns = grid(9)
    q = np.einsum("ni,ij,nj->n", ns, z.imag, ns)
    ns = ns[q < 70].astype(float)
    q = q[q < 70]
    # Each displacement y+a/2 is bounded. Prune adaptively around the midpoint.
    out = []
    for xx, yy in zip(x, y):
        shift = yy + a / 2
        n = ns[q + 2 * (ns @ (z.imag @ shift)) + shift @ z.imag @ shift < cutoff]
        v = n + a / 2
        exponent = -np.pi * np.einsum("ni,ij,nj->n", v + yy, z.imag, v + yy)
        phase = np.pi * np.einsum("ni,ij,nj->n", v, z.real, v) + 2 * np.pi * (
            v @ (xx + z.real @ yy + b / 2)
        )
        out.append(abs(np.sum(np.exp(exponent + 1j * phase))))
    return np.array(out)


if __name__ == "__main__":
    stars = w_stars(3)
    for sheet in (1, 2):
        z, t, reps = data(sheet)
        a, b = char_at_origin(z)
        print("sheet", sheet, "distinguished characteristic", a, b, flush=True)
        for i, j in [(1, 0), (2, 0), (2, 1)]:
            lifts = (stars[i] - stars[j] + reps) @ t.T
            vals = theta_abs(z, lifts, a, b)
            ix = np.argsort(vals)[:2]
            print("pair", i, j, "smallest norms", vals[ix], "lift ids", ix, flush=True)
