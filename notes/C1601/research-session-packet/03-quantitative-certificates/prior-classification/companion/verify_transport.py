from functools import reduce
from itertools import combinations, product

import numpy as np
from scipy.integrate import quad


def tensor(factors):
    return reduce(np.kron, factors)


def spectral_radius(matrix):
    values = np.linalg.eigvalsh(matrix)
    return (values[-1] - values[0]) / 2


def integrate_path(projector, initial, segments):
    state = initial.copy()
    quadrature_cost = 0.0
    exact_cost = 0.0
    error_bound = 0.0
    outside = np.eye(len(state)) - projector
    for duration, control, drift in segments:
        energies, basis = np.linalg.eigh(control + drift)
        coordinates = basis.conj().T @ state

        def evolved(time):
            return basis @ (np.exp(-1j * energies * time) * coordinates)

        integral, error = quad(
            lambda time: np.linalg.norm(outside @ evolved(time)) ** 2,
            0,
            duration,
            epsabs=2e-12,
            epsrel=2e-12,
            limit=2000,
        )
        delta = energies[:, None] - energies[None, :]
        kernel = duration * np.exp(0.5j * delta * duration)
        kernel *= np.sinc(delta * duration / (2 * np.pi))
        coefficients = coordinates.conj()[:, None] * coordinates[None, :]
        coefficients *= basis.conj().T @ projector @ basis
        exact_integral = duration - np.real(np.sum(coefficients * kernel))
        radius = spectral_radius(control)
        quadrature_cost += radius * integral
        exact_cost += radius * exact_integral
        error_bound += radius * error
        state = evolved(duration)
    target = projector - np.outer(initial, initial.conj())
    transition = np.linalg.norm(target @ state) ** 2
    return transition, quadrature_cost, exact_cost, error_bound


def check_block_matrices(rng):
    maximum_ratio = 0.0
    for layers in range(3, 21):
        for _ in range(8):
            sizes = rng.integers(1, 5, size=layers + 1)
            boundaries = np.r_[0, np.cumsum(sizes)]
            matrix = np.zeros((boundaries[-1], boundaries[-1]), dtype=complex)
            for j in range(layers + 1):
                a, b = boundaries[j:j + 2]
                block = rng.normal(size=(b - a, b - a))
                block = block + 1j * rng.normal(size=block.shape)
                matrix[a:b, a:b] = (block + block.conj().T) / 2
                if j < layers:
                    c = boundaries[j + 2]
                    block = rng.normal(size=(b - a, c - b))
                    block = block + 1j * rng.normal(size=block.shape)
                    matrix[a:b, b:c] = block
                    matrix[b:c, a:b] = block.conj().T
            weights = np.minimum(layers - 2, np.maximum(0, np.arange(layers + 1) - 1))
            observable = np.diag(np.repeat(weights, sizes))
            current = 1j * (matrix @ observable - observable @ matrix)
            ratio = np.linalg.norm(current, 2) / spectral_radius(matrix)
            assert ratio <= 1 + 1e-12
            assert np.max(np.abs(current[:boundaries[1]])) < 1e-12
            assert np.max(np.abs(current[boundaries[-2]:])) < 1e-12
            maximum_ratio = max(maximum_ratio, ratio)
    print(f"144 block-matrix tests passed, maximum norm/radius {maximum_ratio:.12f}")


def main():
    rng = np.random.default_rng(20261214)
    identity = np.eye(2, dtype=complex)
    paulis = {
        "I": identity,
        "X": np.array([[0, 1], [1, 0]], dtype=complex),
        "Y": np.array([[0, -1j], [1j, 0]], dtype=complex),
        "Z": np.diag([1, -1]).astype(complex),
    }
    physical_identity = np.eye(32, dtype=complex)
    stabilizers = [tensor([paulis[c] for c in word]) for word in
                   ["XZZXI", "IXZZX", "XIXZZ", "ZXIXZ"]]
    projector = reduce(np.matmul, [(physical_identity + s) / 2 for s in stabilizers])
    logical_z = tensor([paulis["Z"]] * 5)
    values, vectors = np.linalg.eigh(projector @ logical_z @ projector)
    initial = vectors[:, np.argmax(values)]
    assert np.linalg.norm(projector @ projector - projector) < 1e-12
    assert abs(np.trace(projector) - 2) < 1e-12
    assert np.linalg.norm(projector @ initial - initial) < 1e-12
    assert np.linalg.norm(logical_z @ initial - initial) < 1e-12

    for weight in [1, 2]:
        for sites in combinations(range(5), weight):
            for letters in product("XYZ", repeat=weight):
                word = ["I"] * 5
                for site, letter in zip(sites, letters):
                    word[site] = letter
                operator = tensor([paulis[c] for c in word])
                assert np.linalg.norm(projector @ operator @ projector) < 1e-12
    weight_three = tensor([paulis[c] for c in "IYYIX"])
    compressed = projector @ weight_three @ projector
    assert abs(np.trace(compressed)) < 1e-12
    assert np.linalg.norm(compressed, 2) > 1 - 1e-12
    local = np.array([
        tensor([paulis[c] if j == site else identity for j in range(5)])
        for site in range(5) for c in "XYZ"
    ])
    print("Five-qubit projector rank 2, logical Z eigenstate, and exact distance 3 verified")
    print("case drift transition quadrature_cost exact_cost margin integration_error")

    cases = [("logical_X", 0.0, [(1.0, np.pi * local[::3].sum(axis=0) / 2,
                                np.zeros_like(projector))])]
    for trial in range(4):
        controls = [np.einsum("a,aij->ij", rng.normal(size=15), local) for _ in range(5)]
        durations = rng.uniform(0.1, 0.5, size=5)
        drift_coefficients = rng.normal(size=(5, 4))
        for strength in [0.0, 10.0, 100.0]:
            segments = [(duration, control, strength * sum(c * s for c, s in zip(coeff, stabilizers)))
                        for duration, control, coeff in zip(durations, controls, drift_coefficients)]
            cases.append((f"random_{trial}", strength, segments))

    for name, strength, segments in cases:
        transition, numerical, exact, error = integrate_path(projector, initial, segments)
        margin = exact - transition
        assert abs(numerical - exact) < max(1e-10, 10 * error)
        assert margin >= -1e-10
        if name == "logical_X":
            assert abs(transition - 1) < 1e-12
        print(f"{name:10s} {strength:5.0f} {transition:.12g} {numerical:.12g} "
              f"{exact:.12g} {margin:.12g} {error:.3g}")
    check_block_matrices(rng)
    print("All transport tests passed. Numerical evidence supplements the analytic proof.")


if __name__ == "__main__":
    main()
