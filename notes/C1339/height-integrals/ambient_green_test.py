"""Independent Ewald, singularity, and elliptic-logarithm controls."""

import numpy as np
from scipy.integrate import quad

from ambient_green import AREA, HEIGHT, OMEGA, TAU, green, uniformize


def direct_ewald(z):
    # This control uses fully enumerated two-dimensional lattices, with
    # adaptive time integration and no analytical nearest-image subtraction.
    m, n = np.meshgrid(np.arange(-14, 15), np.arange(-14, 15))
    lattice = (m + n * 1j * HEIGHT).ravel()
    lattice = np.concatenate((lattice, lattice + TAU))
    squared = abs(z[:, None] - lattice) ** 2
    keep = (m + n) % 2 == 0
    dual = np.stack((m[keep], n[keep] / HEIGHT), axis=1)
    phase = np.cos(2 * np.pi * np.column_stack((z.real, z.imag)) @ dual.T)
    eigenvalues = (2 * np.pi) ** 2 * (dual**2).sum(axis=1)

    def short_time(t):
        return np.prod(AREA / (4 * np.pi * t) * np.exp(-squared / (4 * t)).sum(axis=1)) - 1

    def long_time(t):
        return np.prod(phase @ np.exp(-t * eigenvalues)) - 1

    return sum(
        quad(fn, a, b, epsabs=1e-12, epsrel=1e-12)[0]
        for fn, a, b in ((short_time, 0, 0.019), (long_time, 0.019, 0.32))
    )


def distance_mod_periods(z):
    reduced = z - TAU * np.rint(z.imag / TAU.imag)
    return abs(reduced - np.rint(reduced.real))


def main():
    # On-curve points and uniformization obtained independently with PARI
    # ellpointtoz and ellztopoint in the differential dx/(2y).
    p = [5.2765517394397849 + 0.36328315797952029j,
         -0.81798412343447213 + 0.92356617454043857j]
    z = uniformize([[8, 11], [0, -17], p, [np.inf, np.inf]])
    reference = np.asarray([2.63952302538300735 / OMEGA, 0.40720749697800199,
                            0.78360 + 0.0873j, 0])
    elliptic_error = distance_mod_periods(z - reference).max()
    assert elliptic_error < 1e-12
    assert distance_mod_periods(uniformize([8, -11]) + z[0]) < 1e-12
    assert green(np.zeros(5)) == np.inf

    z = np.array([[0.09 + 0.04j, 0.77 + 0.07j, 0.31 + 0.02j, 0.47 + 0.17j, 0.55 + 0.01j],
                  [0.11 + 0.012j, 0.037 + 0.01j, 0.123 + 0.02j, 0.05 + 0.17j, 0.1 + 0.011j]])
    values, diagnostics = green(z, diagnostics=True, order=48)
    control = np.array([direct_ewald(row) for row in z])
    error = abs(values - control)
    assert diagnostics["base_long_time_tail_bound"] < 5e-19
    assert np.all(error < 1e-9)
    assert np.allclose(green(z + np.arange(5) + TAU), green(z), atol=5e-12)
    assert np.allclose(green(-z), green(z), atol=5e-12)

    point = np.full(5, 1e-5 + 2e-5j)
    r = np.linalg.norm(point)
    scaled = green(point) * r**8
    leading = 6 * AREA**5 / (4 * np.pi**5)
    assert abs(scaled / leading - 1) < 5e-14
    print(f"Uniformization modulo lattice error <= {elliptic_error:.2e}")
    print(f"Independent direct Ewald error <= {error.max():.2e}")
    print("Base/refined differences =", diagnostics["absolute_difference"])
    print(f"Fundamental-solution coefficient = {scaled:.12e}")


if __name__ == "__main__":
    main()
