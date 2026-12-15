from collections import deque
from itertools import product
from functools import reduce
import numpy as np


def multiply(g, h, q):
    x, y, a, b, c, d = g
    X, Y, A, B, C, D = h
    return ((x + a*X + b*Y) % q, (y + c*X + d*Y) % q,
            (a*A + b*C) % q, (a*B + b*D) % q,
            (c*A + d*C) % q, (c*B + d*D) % q)


def inverse(g, q):
    x, y, a, b, c, d = g
    return ((-d*x + b*y) % q, (c*x - a*y) % q,
            d, -b % q, -c % q, a)


def generated(seeds, q):
    edges = set(seeds) | {inverse(g, q) for g in seeds}
    identity = (0, 0, 1, 0, 0, 1)
    seen = {identity}
    queue = deque([identity])
    while queue:
        g = queue.popleft()
        for h in edges:
            z = multiply(g, h, q)
            if z not in seen:
                seen.add(z)
                queue.append(z)
    return seen


def normal_closure(seed, ambient_generators, q):
    seeds = {seed}
    while True:
        subgroup = generated(seeds, q)
        additions = {
            multiply(multiply(a, h, q), inverse(a, q), q)
            for a in ambient_generators for h in subgroup
        } - subgroup
        if not additions:
            return subgroup
        seeds |= additions


def check_groups():
    identity_matrix = (1, 0, 0, 1)
    q = 5
    generators = [(1, 0, *identity_matrix), (0, 1, *identity_matrix),
                  (0, 0, 1, 1, 0, 1), (0, 0, 1, 0, 1, 1)]
    group = generated(generators, q)
    assert len(group) == 3000
    expected = [25, 50, 3000]
    samples = [generators[0], (2, 3, 4, 0, 0, 4), generators[2]]
    for g, size in zip(samples, expected):
        closure = normal_closure(g, generators, q)
        assert len(closure) == size
        print('full branch q=5 normal closure size', len(closure))
    total = 0
    for q, primitive in [(5, 2), (7, 3)]:
        generators = [(1, 0, *identity_matrix), (0, 1, *identity_matrix),
                      (0, 0, primitive, 0, 0, pow(primitive, -1, q))]
        group = generated(generators, q)
        assert len(group) == q*q*(q-1)
        for g in sorted(group):
            x, y, a, _, _, _ = g
            if a == 1:
                expected = {h for h in group if h[2:] == identity_matrix
                            and (x != 0 or h[0] == 0) and (y != 0 or h[1] == 0)}
            else:
                powers = {1}
                z = a
                while z != 1:
                    powers.add(z)
                    z = z*a % q
                expected = {h for h in group if h[2] in powers}
            assert normal_closure(g, generators, q) == expected
            total += 1
        print('torus branch q=', q, 'all', len(group), 'normal closures passed')
    print(total + 3, 'normal-closure tests passed')


def tensor(factors):
    return reduce(np.kron, factors)


def check_quantum():
    V = np.zeros((16, 2), complex)
    V[[3, 12], 0] = 1/np.sqrt(2)
    V[[0, 15], 1] = 1/np.sqrt(2)
    P = V @ V.conj().T
    I = np.eye(2)
    paulis = [np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1])]
    for site, pauli in product(range(4), paulis):
        op = tensor([pauli if j == site else I for j in range(4)])
        assert np.linalg.norm(V.conj().T @ op @ V) < 1e-12
    witness = tensor([paulis[2], I, paulis[2], I])
    assert np.allclose(V.conj().T @ witness @ V, np.diag([-1, 1]))
    charge = sum(tensor([paulis[2] if j == site else I for j in range(4)]) for site in range(4))
    energies = np.pi*np.diag(charge)/4
    for t in np.linspace(0, 1, 1001):
        U = np.diag(np.exp(-1j*t*energies))
        A = V.conj().T @ U @ V
        assert np.allclose(A, np.diag([1, np.cos(np.pi*t)]), atol=1e-12)
    rng = np.random.default_rng(20261215)
    for _ in range(64):
        phases = rng.uniform(-np.pi, np.pi, (4, 2))
        angle = np.array([sum(phases[j, int(bit)] for j, bit in enumerate(f'{x:04b}')) for x in range(16)])
        z = np.exp(1j*angle)
        U = np.diag(z)
        average = np.trace(P @ U.conj().T @ P @ U).real/2
        graph_leakage = np.sum(abs(P)**2 * abs(z[:, None]-z[None, :])**2)/4
        assert abs(average+graph_leakage-1) < 1e-12
    print('four-qubit exact distance, 1001 path samples, 64 weighted-graph checks passed')


if __name__ == '__main__':
    check_groups()
    check_quantum()
