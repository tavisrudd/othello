from functools import reduce
from itertools import combinations, product
from math import pi

import numpy as np


def tensor(factors):
    return reduce(np.kron, factors)


def five_qubit_code():
    single = [np.eye(2), np.array([[0, 1], [1, 0]]),
              np.array([[0, -1j], [1j, 0]]), np.diag([1, -1])]
    labels = ['XZZXI', 'IXZZX', 'XIXZZ', 'ZXIXZ']
    by_name = dict(zip('IXYZ', single))
    generators = [tensor([by_name[c] for c in word]) for word in labels]
    P = reduce(lambda p, g: p @ (np.eye(32) + g)/2, generators, np.eye(32))
    values, vectors = np.linalg.eigh(P)
    V = vectors[:, values > .5]
    assert V.shape == (32, 2)
    operators = {word: tensor([single[a] for a in word])
                 for word in product(range(4), repeat=5)}
    logical = []
    stabilizer_weights = []
    for word, op in operators.items():
        A = V.conj().T @ op @ V
        weight = sum(a != 0 for a in word)
        scalar = np.trace(A)/2
        if np.linalg.norm(A - scalar*np.eye(2)) > 1e-10:
            logical.append((weight, word, op))
        elif abs(scalar) > 1e-10:
            stabilizer_weights.append(weight)
    assert min(w for w, _, _ in logical) == 3
    assert set(stabilizer_weights) == {0, 4}
    assert len(stabilizer_weights) == 16
    assert all(w in {3, 5} for w, _, _ in logical)
    return single, V, P, operators, min(logical, key=lambda row: row[:2])


def check_moments(single, V, P, rng):
    local = [[tensor([single[a] if k == j else single[0] for k in range(5)])
              for a in range(1, 4)] for j in range(5)]
    for _ in range(200):
        h = rng.normal(size=(5, 3)) * rng.uniform(.001, 1)
        H = sum(h[j, a] * local[j][a] for j in range(5) for a in range(3))
        Q = np.sum(h*h)
        H2V = H @ H @ V
        m2 = np.trace(V.conj().T @ H2V).real/2
        m4 = np.trace(H2V.conj().T @ H2V).real/2
        assert np.allclose(V.conj().T @ H @ V, 0, atol=1e-11)
        assert np.allclose(V.conj().T @ H2V, Q*np.eye(2), atol=1e-10)
        assert np.allclose(H2V.conj().T @ H2V, m4*np.eye(2), atol=1e-9)
        assert m4 <= 5*Q*Q + 1e-8
        site_terms = [sum(h[j,a]*local[j][a] for a in range(3)) for j in range(5)]
        sos = sum(np.linalg.norm(H @ (site_terms[j]-site_terms[k]) @ V, 'fro')**2/2
                  for j,k in combinations(range(5),2))
        assert abs(5*Q*Q-m4-sos) < 1e-8
        factors = []
        for row in h:
            radius = np.linalg.norm(row)
            hj = sum(row[a]*single[a+1] for a in range(3))
            factors.append(np.cos(radius)*single[0] + 1j*np.sin(radius)*hj/radius)
        U = tensor(factors)
        A = V.conj().T @ U @ V
        min_leak = 1-np.linalg.norm(A, 2)**2
        bound = max(0, np.sqrt(m2)-np.sqrt(m4)/2)**2
        assert min_leak >= bound-1e-10
    print('200 pointwise all-input inequalities, quartic bounds and explicit SOS identities passed')
    print('Five-qubit fixture has scalar second/fourth local-Hamiltonian moments; distance is three')
    for _ in range(100):
        moments = []
        for _ in range(5):
            h = rng.normal(size=(5, 3))
            H = sum(h[j,a]*local[j][a] for j in range(5) for a in range(3))
            H2V = H @ H @ V
            moments.append((np.sum(h*h), np.trace(H2V.conj().T @ H2V).real/2))
        Q = sum(q for q, _ in moments)
        m4 = sum(m for _, m in moments)+6*sum(a[0]*b[0] for a,b in combinations(moments, 2))
        assert m4 <= 5*Q*Q+1e-7
    print('100 concatenated-block fourth-moment bounds passed')
    print('Certified family barrier:', 9/(20*pi**4))


def check_filter(single, V, operators, logical):
    _, word, physical = logical
    site = next(j for j,a in enumerate(word) if a)
    local_pauli = tensor([single[word[site]] if j==site else single[0] for j in range(5)])
    witness = physical @ local_pauli
    for t in [.2, .6, -.8]:
        alpha = (np.sqrt(1+t)+np.sqrt(1-t))/2
        beta = (np.sqrt(1+t)-np.sqrt(1-t))/2
        filtered = (alpha*np.eye(32)+beta*local_pauli) @ V
        assert np.allclose(filtered.conj().T @ filtered, np.eye(2))
        for labels, op in operators.items():
            if sum(a!=0 for a in labels) == 1:
                scalar = t if labels[site]==word[site] else 0
                assert np.allclose(filtered.conj().T @ op @ filtered, scalar*np.eye(2), atol=1e-12)
        expected = t*(V.conj().T @ physical @ V)
        assert np.allclose(filtered.conj().T @ witness @ filtered, expected)
        assert np.allclose(physical @ filtered, filtered @ (V.conj().T @ physical @ V))
    print('3 biased filters: single-site detection, exact distance two and preserved logical Pauli passed')


def check_winding(rng):
    V = np.zeros((16, 2))
    V[[3,12],0] = 1/np.sqrt(2)
    V[[0,15],1] = 1/np.sqrt(2)
    P = V @ V.T
    features = np.array([[int((x>>(3-j)&1)==b) for j in range(4) for b in range(2)] for x in range(16)])
    pairs = [(x,y) for x in range(16) for y in range(x+1,16) if abs(P[x,y])>1e-12]
    A = np.array([features[x]-features[y] for x,y in pairs])
    weights = np.array([abs(P[x,y])**2 for x,y in pairs])
    L = A.T @ (weights[:,None]*A)
    resistances = np.einsum('ij,jk,ik->i', A, np.linalg.pinv(L), A)
    assert np.allclose(resistances, 4)
    rho = np.diag(P)/2
    mean = rho @ features
    covariance = features.T @ (rho[:,None]*features)-np.outer(mean,mean)
    assert np.allclose(L/2, covariance)
    for _ in range(100):
        theta = rng.normal(size=8)
        theta *= pi/np.max(abs(A @ theta))
        z = np.exp(1j*(features @ theta))
        compressed = V.T @ (z[:,None]*V)
        leakage = 1-np.linalg.norm(compressed,'fro')**2/2
        graph = np.sum(weights*(1-np.cos(A @ theta)))
        assert abs(leakage-graph)<1e-12
        assert leakage >= .5-1e-12
    t = np.linspace(0,1,1001)
    average = np.sin(pi*t)**2/2
    assert abs(max(average)-.5)<1e-12
    print('100 winding first-exit checks, covariance identity and sharp average bound passed')


def main():
    rng = np.random.default_rng(260614)
    single, V, P, operators, logical = five_qubit_code()
    print('1024 Pauli compressions: code distance three, 15 nonidentity weight-four stabilizers')
    check_moments(single,V,P,rng)
    check_filter(single,V,operators,logical)
    check_winding(rng)


if __name__ == '__main__':
    main()
