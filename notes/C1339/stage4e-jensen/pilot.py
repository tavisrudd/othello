"""Numerical elliptic disintegration of the fitted z and w theta ratios."""
import json
import os
from pathlib import Path
import sys
from time import perf_counter

os.environ["OPENBLAS_NUM_THREADS"] = "1"
sys.dont_write_bytecode = True
import numpy as np
import sympy as sp
from sympy import ZZ
from sympy.polys.matrices import DomainMatrix
from sympy.polys.matrices.normalforms import smith_normal_decomp

CARD = Path(__file__).resolve().parent.parent
TAU = 0.5 + 0.131733450952141295j
PERIODS = {
    "w": (3 * TAU, [0, 0, 0, 1, -1], [1, -1, -1, -1, 0],
          [-1, 1, 1, 2, -1], [2, -2, -1, -1, -1]),
    "z": (TAU, [-2, -2, 0, -2, 3], [3, 1, 1, 1, -2],
          [-1, -1, -1, 0, 1], [1, 0, 1, 0, 0]),
}
FITS = {"w": "w-fit-r7.npz", "z": "z-fit-r6.npz"}
DEGREE = 5
GENERATOR = np.array([1, 29, 17, 45, 55, 23, 37, 9])


def torus_basis(axis_a, axis_b):
    axis = sp.Matrix(np.column_stack((axis_a, axis_b)).tolist())
    normal, left, right = (
        mat.to_Matrix()
        for mat in smith_normal_decomp(DomainMatrix.from_Matrix(axis).convert_to(ZZ))
    )
    assert left * axis * right == normal
    assert abs(normal[0, 0]) == abs(normal[1, 1]) == 1
    full = sp.Matrix.hstack(axis, left.inv()[:, 2:])
    assert abs(full.det()) == 1
    return np.asarray(full[:, 2:], dtype=int)


class Sections:
    def __init__(self, data, coefficients, model, radius=6):
        self.tau, *periods = PERIODS[model]
        self.p, self.q, self.r, self.s = map(np.array, periods)
        self.axis_a, self.axis_b = np.r_[self.p, self.q], np.r_[self.r, self.s]
        self.Z, self.a, self.b = [data[k] for k in ("Z", "a", "b")]
        self.X, self.Y = self.Z.real, self.Z.imag
        self.coeff = coefficients
        axis = self.p + self.Z @ self.q
        assert np.max(abs(self.tau * axis - (self.r + self.Z @ self.s))) < 1e-11
        assert self.p @ self.s - self.q @ self.r == DEGREE
        ns = np.indices((2 * radius + 1,) * 5, dtype=np.int16).reshape(5, -1).T - radius
        qf = np.einsum("ij,ij->i", ns @ self.Y, ns)
        self.n = np.asarray(ns[qf < 64], dtype=float)
        self.nint = self.n.astype(np.int16)
        self.ny, self.nx = self.n @ self.Y, self.n @ self.X
        self.yy = qf[qf < 64]
        self.xx = np.einsum("ij,ij->i", self.nx, self.n)
        self.residues = self.nint % 3

    def log_and_phase(self, x_in, y_in, level):
        int_x = np.floor(x_in)
        int_y = np.floor(y_in + 0.5)
        x, y = x_in - int_x, y_in - int_y
        center = -np.rint(level * (y + self.a)).astype(int)
        v = center + level * self.a
        w = v + level * y
        qy = self.yy + 2 * self.ny @ w + w @ self.Y @ w
        use = qy < 15 * level
        n = self.n[use]
        qx = self.xx[use] + 2 * self.nx[use] @ v + v @ self.X @ v
        phase = np.pi * qx / level + 2 * np.pi * (n + v) @ (x + self.X @ y + self.b)
        summand = np.exp(-np.pi * qy[use] / level + 1j * phase)
        if level == 3:
            residues = (self.residues[use] + center) % 3
            index = residues @ np.array([81, 27, 9, 3, 1])
            summand *= self.coeff[index]
        value = np.sum(summand)
        norm = np.log(abs(value))
        factor_phase = 2 * np.pi * level * (
            self.a @ int_x
            - int_y @ self.X @ int_y / 2
            - int_y @ (x + self.X @ y + self.b)
        )
        return norm, norm + np.pi * level * y_in @ self.Y @ y_in + 1j * (np.angle(value) + factor_phase)

    def on_axis(self, origin, t, level):
        y = t.imag / self.tau.imag
        x = t.real - self.tau.real * y
        coordinates = origin + x * self.axis_a + y * self.axis_b
        return self.log_and_phase(coordinates[:5], coordinates[5:], level)

    def elliptic_zeros(self, origin, level):
        degree = DEGREE * level
        z0 = origin[:5] + self.Z @ origin[5:]
        p, q, r, s = self.p, self.q, self.r, self.s
        tau = self.tau
        v = p + self.Z @ q
        line = level * (q @ (z0 + self.b) - self.a @ p - q @ p / 2)
        quadratic = level * (q @ v) / 2
        constant = (
            quadratic * tau**2 + line * tau + level * self.a @ r
            - level * (s @ self.Z @ s) / 2 - level * s @ (z0 + self.b)
        )
        beta = -tau / 2 - constant / degree
        base = tau / 2
        sites = base + np.arange(degree) / degree
        values = np.array([
            self.on_axis(origin, t, level)[1] + 2j * np.pi * (quadratic * t**2 + line * t)
            for t in sites
        ])
        values = np.exp(values - max(values.real))
        residues = np.fft.fft(values) / degree
        central = int(np.rint(-degree * (beta + base).imag / tau.imag))
        modes = np.arange(central - 44, central + 45)
        exponents = 1j * np.pi * tau * modes**2 / degree + 2j * np.pi * modes * (beta + base)
        weights = np.exp(exponents - exponents.real.max())
        reference = np.array([weights[modes % degree == r].sum() for r in range(degree)])
        terms = residues[modes % degree] * weights / reference[modes % degree]
        polynomial_zeros = np.polynomial.polynomial.polyroots(terms)
        distance = abs(polynomial_zeros)
        keep = (distance > np.exp(-np.pi * tau.imag) * 0.99) & (distance < np.exp(np.pi * tau.imag) * 1.01)
        polynomial_zeros = polynomial_zeros[keep]
        derivative = np.polynomial.polynomial.polyder(terms)
        for _ in range(4):
            polynomial_zeros -= (
                np.polynomial.polynomial.polyval(polynomial_zeros, terms)
                / np.polynomial.polynomial.polyval(polynomial_zeros, derivative)
            )
        y = 0.5 - np.log(abs(polynomial_zeros)) / (2 * np.pi * tau.imag)
        candidates = (0 <= y) & (y < 1)
        roots = base + np.angle(polynomial_zeros[candidates]) / (2 * np.pi)
        roots = roots + 1j * tau.imag * (y[candidates] - 0.5)
        if len(roots) != degree:
            raise ValueError(f"expected {degree} elliptic roots, found {len(roots)}")
        return roots

    def mean(self, origin, anchors):
        totals = np.zeros(len(anchors))
        packets = []
        for base, level, factor in ((origin, 3, 2), (-origin, 3, 2), (origin, 1, -12)):
            zeros = self.elliptic_zeros(base, level)
            terms = [
                self.on_axis(base, anchor, level)[0] - np.sum(green(anchor - zeros, self.tau))
                for anchor in anchors
            ]
            packets.append(terms)
            totals += factor * np.array(terms)
        return totals, packets


def green(z, tau):
    b = tau.imag
    y = z.imag / b
    x = z.real - tau.real * y
    z = x % 1 + tau * (y % 1) + (1 + tau) / 2
    n = np.arange(-9, 10)
    values = np.exp(1j * np.pi * tau * n[:, None]**2 + 2j * np.pi * n[:, None] * z)
    q = np.exp(2j * np.pi * tau)
    log_eta = -np.pi * b / 12 + np.log(abs(1 - q ** np.arange(1, 33))).sum()
    return np.log(abs(values.sum(axis=0))) - np.pi * z.imag**2 / b - log_eta


def main():
    model = sys.argv[1]
    data = np.load(CARD / "stage4e-complex" / f"{model}-points.npz", allow_pickle=False)
    coeff = np.load(CARD / "stage4e-analytic-fit" / FITS[model], allow_pickle=False)["coeff"]
    section = Sections(data, coeff, model)
    basis = torus_basis(section.axis_a, section.axis_b)
    anchor = 0.17 + section.tau * 0.29
    other = 0.63 + section.tau * 0.71
    origin = basis @ (np.arange(1, 9) / 11)
    start = perf_counter()
    first, packets = section.mean(origin, [anchor, other])
    first_time = perf_counter() - start
    assert abs(first[0] - first[1]) < 1e-5, (first, packets)
    print(json.dumps({
        "first_fibre": first.tolist(), "first_factor_means": packets,
        "axis_complement": basis.tolist(),
    }), flush=True)
    print(f"first_fibre_seconds {first_time:.6f}", file=sys.stderr, flush=True)
    if "--first" in sys.argv:
        return
    rng = np.random.default_rng(133945)
    shifts = rng.integers(0, 2**32, size=(4, 8), dtype=np.uint32)
    out = []
    for size in ((128,) if "--refine" in sys.argv else (8, 32)):
        start = perf_counter()
        means = []
        values = []
        for shift in shifts:
            points = ((np.arange(size)[:, None] * GENERATOR / size)
                      + (shift.astype(float) + 0.5) / 2**32) % 1
            sample = [section.mean(basis @ u, [anchor])[0][0] for u in points]
            values.extend(sample)
            means.append(float(np.mean(sample)))
        mean = float(np.mean(means))
        se = float(np.std(means, ddof=1) / np.sqrt(len(shifts)))
        out.append({
            "points_per_shift": size, "shift_means": means, "mean": mean,
            "shift_standard_error": se, "t95_half_width": 3.182446305 * se,
            "observed_point_variance": float(np.var(values, ddof=1)),
        })
        print(f"lattice_size {size} seconds {perf_counter()-start:.4f} {out[-1]}", file=sys.stderr, flush=True)
    print(json.dumps({"shifts": shifts.tolist(), "generator": GENERATOR.tolist(), "lattices": out}))


if __name__ == "__main__":
    main()
