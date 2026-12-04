"""Test the degree-five theta restriction on the z-axis principal Jacobian."""
import ctypes as ct
from fractions import Fraction
import json
import os
from pathlib import Path
import sys
from time import perf_counter

os.environ["OPENBLAS_NUM_THREADS"] = "1"
sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "stage4e-pilot"))

import numpy as np
from scipy.optimize import root
import sympy as sp

from lattice import E, build

TAU = 0.5 + 0.131733450952141295j
X0 = np.array([21, 74, 105, 18, 91]) / 128
Y0 = np.array([17, 81, 47, 101, 64]) / 128
DOUBLE_POINTER = ct.POINTER(ct.c_double)


def point(y):
    return complex(y[0] + TAU * y[1])


def coordinates(z):
    y = z.imag / TAU.imag
    return np.array([z.real - TAU.real * y, y])


class Theta:
    def __init__(self, library):
        self.lib = ct.CDLL(library)
        self.lib.setup.argtypes = [DOUBLE_POINTER] * 4 + [ct.c_int]
        self.lib.periods.argtypes = [DOUBLE_POINTER]
        self.lib.evaluate.argtypes = [ct.c_double] * 2 + [DOUBLE_POINTER]
        self.lib.elliptic_green.argtypes = [ct.c_double] * 2
        self.lib.elliptic_green.restype = ct.c_double
        basis = build(three_line="a")
        a, b = sp.eye(10)[:, 0], sp.eye(10)[:, 5]
        self.lattice_axis = basis.inv() * sp.Matrix.hstack(a, b)
        assert all(v.q == 1 for v in self.lattice_axis)
        assert self.lattice_axis[:, 0] == sp.eye(10)[:, 0]
        assert sp.gcd_list(list(self.lattice_axis[1:, 1])) == 1
        assert (a.T * E * b)[0] == 5
        self.period_coefficients(basis)
        self.answer = np.empty(4)
        self.setup(False)
        periods = np.empty(60)
        self.lib.periods(periods.ctypes.data_as(DOUBLE_POINTER))
        periods = periods.view(np.complex128)
        self.omega, self.axis = periods[:25].reshape(5, 5), periods[25:]
        integral = np.array(self.lattice_axis, dtype=float)
        embedded = integral[:5] + self.omega @ integral[5:]
        assert np.max(abs(embedded[:, 0] - self.axis)) < 1e-11
        assert np.max(abs(embedded[:, 1] - TAU * self.axis)) < 1e-11
        self.origin = X0 + self.omega @ Y0
        self.metric = np.linalg.inv(self.omega.imag)

    def period_coefficients(self, basis):
        tau = sp.symbols("tau")
        periods = basis[:5, :] + tau * basis[5:, :]
        omega = (periods[:, :5].inv() * periods[:, 5:]).applyfunc(sp.cancel)
        coefficient = omega.diff(tau)
        assert coefficient.diff(tau) == sp.zeros(5)
        constant = omega.subs(tau, 0)
        for matrix in (constant, coefficient):
            assert all(sp.Rational(float(value)) == value for value in matrix)
        self.period_constant = np.ascontiguousarray(np.array(constant, dtype=float))
        self.period_linear = np.ascontiguousarray(np.array(coefficient, dtype=float))
        assert periods[:, :5] * sp.eye(5)[:, 0] == sp.eye(5)[:, 0]
        assert coefficient.inv()[0, 0] == 5
        lower_b, upper_b = sp.Rational(13, 100), sp.Rational(33, 250)
        lower_y = lower_b * coefficient - sp.eye(5) / 64
        assert all(lower_y[:k, :k].det() > 0 for k in range(1, 6))
        slope = sp.Matrix([sp.Rational(float(y)) for y in Y0])
        height = sp.Rational(9, 100)
        assert slope[0] + 5 * height / lower_b < 4
        assert (
            upper_b * (slope.T * coefficient * slope)[0]
            + 2 * slope[0] * height + 5 * height**2 / lower_b < sp.Rational(19, 10)
        )

    def setup(self, interval):
        assert self.lib.setup(
            self.period_constant.ctypes.data_as(DOUBLE_POINTER),
            self.period_linear.ctypes.data_as(DOUBLE_POINTER),
            X0.ctypes.data_as(DOUBLE_POINTER),
            Y0.ctypes.data_as(DOUBLE_POINTER),
            interval,
        )

    def evaluate(self, z):
        assert self.lib.evaluate(z.real, z.imag, self.answer.ctypes.data_as(DOUBLE_POINTER))
        return complex(*self.answer[:2]), self.answer[2:].copy()

    def log_metric(self, z):
        value = self.evaluate(z)[0]
        imag = (self.origin + self.axis * z).imag
        return np.log(abs(value)) - np.pi * imag @ self.metric @ imag

    def green(self, z):
        z = point(coordinates(z) % 1)
        return self.lib.elliptic_green(z.real, z.imag)


class Restriction:
    def __init__(self, theta):
        periods = np.array(theta.lattice_axis, dtype=int)
        assert np.array_equal(periods[:, 0], np.eye(10, dtype=int)[:, 0])
        p, q = periods[:5, 1], periods[5:, 1]
        self.shift = (q @ theta.origin - (q @ p) / 2) / 5
        self.residues = np.arange(-2, 3)
        self.frequencies = 5 * np.arange(-12, 13)[None, :] + self.residues[:, None]
        self.weights = np.exp(1j * np.pi * TAU * self.frequencies**2 / 5)
        base = point([0.13, 0.37])
        samples = np.array([theta.evaluate(base + j / 5)[0] for j in range(5)])
        phases = np.exp(-2j * np.pi * self.residues[:, None] * np.arange(5) / 5)
        self.coefficients = phases @ samples / (5 * self.basis(base))

    def basis(self, z):
        wave = np.exp(2j * np.pi * self.frequencies * (z + self.shift))
        return np.sum(self.weights * wave, axis=1)

    def __call__(self, z):
        return self.coefficients @ self.basis(z)


def find_zeros(restriction):
    def objective(vector):
        z = complex(*vector)
        value = restriction(point(coordinates(z) % 1))
        return [value.real, value.imag]

    grid = (np.arange(8) + 0.5) / 8
    seeds = sorted((abs(restriction(point([x, y]))), x, y) for x in grid for y in grid)
    zeros = []
    for _, x, y in seeds:
        result = root(objective, [point([x, y]).real, point([x, y]).imag], tol=1e-10)
        z = point(coordinates(complex(*result.x)) % 1)
        if not result.success and np.linalg.norm(objective([z.real, z.imag])) > 1e-12:
            continue
        if all(np.linalg.norm((coordinates(z - other) + 0.5) % 1 - 0.5) > 1e-5 for other in zeros):
            zeros.append(z)
        if len(zeros) == 5:
            return sorted(zeros, key=lambda z: z.real)
    raise RuntimeError(f"only {len(zeros)} zeros found")


def ball_midpoint_and_error(theta, point):
    value, widths = theta.evaluate(point)
    parts = Fraction(value.real), Fraction(value.imag)
    # FLINT radii and a conservative allowance for midpoint rounding to double.
    error = sum(2 * Fraction(float(width)) for width in widths)
    error += max(1, abs(parts[0]), abs(parts[1])) * Fraction(1, 2**50)
    return parts, error


def verify_root(theta, zero):
    radius = Fraction(1, 2**26)
    step = Fraction(1, 2**25)
    second_derivative_bound = 7 * 10**10
    center = complex(np.round(zero.real * 2**35), np.round(zero.imag * 2**35)) / 2**35
    assert abs(Fraction(center.imag)) + radius < Fraction(9, 100)
    at_center, error_center = ball_midpoint_and_error(theta, center)
    at_plus, error_plus = ball_midpoint_and_error(theta, center + float(step))
    at_minus, error_minus = ball_midpoint_and_error(theta, center - float(step))
    secant_lower = max(abs(b - a) for a, b in zip(at_plus, at_minus)) / (2 * step)
    derivative_error = (error_plus + error_minus) / (2 * step) + second_derivative_bound * step / 2
    remainder = sum(abs(part) for part in at_center) + error_center
    remainder += radius * derivative_error + second_derivative_bound * radius**2 / 2
    assert remainder < radius * secant_lower, float(remainder / (radius * secant_lower))
    return {
        "center_complex": [center.real, center.imag],
        "radius": float(radius),
        "remainder_to_linear_bound": round(float(remainder / (radius * secant_lower)), 6),
        "zeros_counted_with_multiplicity": 1,
    }


def run(library, timing):
    theta = Theta(library)
    start = perf_counter()
    restriction = Restriction(theta)
    zeros = find_zeros(restriction)
    root_time = perf_counter() - start
    test_points = [point(p) for p in ([0.07, 0.11], [0.36, 0.48], [0.65, 0.22], [0.89, 0.93])]
    comparisons = [abs(1 - restriction(z) / theta.evaluate(z)[0]) for z in test_points]
    assert max(comparisons) < 1e-11
    if timing:
        print(f"interpolation and root search {root_time:.3f} s", file=sys.stderr, flush=True)
    theta.setup(True)
    start = perf_counter()
    contours = [verify_root(theta, zero) for zero in zeros]
    contour_time = perf_counter() - start
    if timing:
        print(f"Rouché checks {contour_time:.3f} s", file=sys.stderr, flush=True)
    root_coordinates = np.array([coordinates(z) for z in zeros])
    assert np.all((root_coordinates > 0.001) & (root_coordinates < 0.999))
    assert min(abs(z - other) for i, z in enumerate(zeros) for other in zeros[i+1:]) > 0.001
    theta.setup(False)
    anchors = [point(p) for p in ([0.10, 0.17], [0.31, 0.44], [0.59, 0.36], [0.75, 0.64])]
    start = perf_counter()
    anchor_means = [theta.log_metric(a) - sum(theta.green(a - z) for z in zeros) for a in anchors]
    anchor_time = perf_counter() - start
    direct = []
    quad_start = perf_counter()
    for n in (12, 24, 32):
        direct.append(float(np.mean([
            theta.log_metric(point([(i + 0.372) / n, (j + 0.619) / n]))
            for i in range(n) for j in range(n)
        ])))
    if timing:
        print(json.dumps({
            "seconds_root_search": root_time, "seconds_root_certificate": contour_time,
            "seconds_four_anchors": anchor_time, "seconds_direct_quadrature": perf_counter()-quad_start,
        }), file=sys.stderr)
    return {
        "axis_period_coordinates": np.array(theta.lattice_axis, dtype=int).tolist(),
        "fibre_origin_x": X0.tolist(),
        "fibre_origin_y": Y0.tolist(),
        "roots_elliptic_coordinates": np.round(root_coordinates, 12).tolist(),
        "root_disks": contours,
        "anchor_means": np.round(anchor_means, 11).tolist(),
        "interpolation_relative_error_below": 1e-11,
        "quadrature_grids": [12, 24, 32],
        "direct_means": np.round(direct, 11).tolist(),
    }


if __name__ == "__main__":
    print(json.dumps(run(sys.argv[1], "--timing" in sys.argv), sort_keys=True, indent=2))
