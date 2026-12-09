#!/usr/bin/env python3
"""C1415 triage cheap checks (floating-point, triage-grade; not a paper-facing certificate).

Checks, written fresh for C1415 (no packet code is imported or run):

  jac_conference   Packet note 03 Proposition: spectrum of DF_C, F(X) = offdiag(X^2)
                   (Kulakowski-Gawronski-Gronek gradient triad dynamics = Cisneros-Velarde
                   et al. pure-influence model) on symmetric zero-diagonal matrices at the
                   Paley conference matrices of orders 6 and 10, compared with
                   0^(m^2+2-n), (+-sqrt(2n))^(n-1), (+-2 sqrt(n-1))^(m(m+1)/2-n).
  thermal_n6       Packet note 01: on the four-phase clock grid at n = 6 (common phase fixed
                   at the apex), Gibbs weights exp(beta W) give R = I + alpha C; alpha > 0;
                   the precision matrix R^-1 has off-diagonal signs -C.
  etf_projected    Extraction candidate E1: Jacobian of the projected pure-influence model
                   f(Z) = offdiag(Z^2) - tr(Z^3) Z on symmetric zero-diagonal matrices at
                   Z = S/||S||_F for two-eigenvalue Seidel matrices S (orders 6, 10 conference;
                   order 16 regular two-graph from the 4x4 rook's graph). Eigenvalues are
                   reported multiplied by ||S||_F = sqrt(n(n-1)), rounded to 6 decimals.

Usage:  python3 -I c1415_cheap_checks.py            # print canonical JSON to stdout
        python3 -I c1415_cheap_checks.py --check F  # compare with tracked JSON F, exit 1 on drift
"""
import itertools as it
import json
import sys
from collections import Counter

import numpy as np


def paley(q):
    if q == 5:
        F = list(range(5)); sq = {1, 4}
        sub = lambda a, b: (a - b) % 5
    elif q == 9:  # F_9 = F_3[i], i^2 = -1
        F = [(a, b) for a in range(3) for b in range(3)]
        mul = lambda x, y: ((x[0]*y[0] - x[1]*y[1]) % 3, (x[0]*y[1] + x[1]*y[0]) % 3)
        sq = {mul(x, x) for x in F if x != (0, 0)}
        sub = lambda x, y: ((x[0] - y[0]) % 3, (x[1] - y[1]) % 3)
    else:
        raise ValueError(q)
    zero = F[0]
    chi = lambda x: 0 if x == zero else (1 if x in sq else -1)
    n = q + 1
    C = np.ones((n, n)); C[0, 0] = 0
    C[1:, 1:] = [[chi(sub(x, y)) for y in F] for x in F]
    assert np.array_equal(C @ C, q * np.eye(n)) and np.array_equal(C, C.T)
    return C


def rook16():
    V = list(it.product(range(4), repeat=2)); n = 16
    A = np.array([[1.0 if (u != v and (u[0] == v[0] or u[1] == v[1])) else 0.0 for v in V] for u in V])
    S = np.ones((n, n)) - np.eye(n) - 2 * A
    ev = np.round(np.linalg.eigvalsh(S), 9)
    assert sorted(set(ev)) == [-5.0, 3.0]
    return S


def spectrum(J, scale=1.0):
    ev = np.linalg.eigvals(J)
    assert np.allclose(ev.imag, 0, atol=1e-8)
    c = Counter(float(x) for x in np.round(ev.real * scale, 6) + 0.0)
    return [[k, c[k]] for k in sorted(c)]


def sym_basis(n):
    return list(it.combinations(range(n), 2))


def jac_gtd(C):
    n = len(C); E = sym_basis(n); J = np.zeros((len(E), len(E)))
    for b, (k, l) in enumerate(E):
        H = np.zeros((n, n)); H[k, l] = H[l, k] = 1
        D = C @ H + H @ C
        J[:, b] = [D[i, j] for i, j in E]
    return J


def jac_projected(S):
    n = len(S); N = np.linalg.norm(S); Z = S / N
    E = sym_basis(n); J = np.zeros((len(E), len(E))); t3 = np.trace(Z @ Z @ Z)
    for b, (k, l) in enumerate(E):
        H = np.zeros((n, n)); H[k, l] = H[l, k] = 1
        D = Z @ H + H @ Z; np.fill_diagonal(D, 0)
        D = D - 3 * np.trace(Z @ Z @ H) * Z - t3 * H
        J[:, b] = [D[i, j] for i, j in E]
    return J, N


def main():
    out = {'schema': 'c1415-cheap-checks/1'}
    res = {}
    for q in (5, 9):
        C = paley(q); n = q + 1; m = n // 2; s = np.sqrt(n - 1); b = m * (m + 1) // 2
        J = jac_gtd(C); assert np.array_equal(J, J.T)
        ev = np.sort(np.linalg.eigvalsh(J))
        claim = np.sort([0.0] * (m*m + 2 - n) + [np.sqrt(2*n), -np.sqrt(2*n)] * (n - 1)
                        + [2*s, -2*s] * (b - n))
        res[str(n)] = {'matches_packet_formula': bool(np.allclose(ev, claim, atol=1e-8)),
                       'spectrum': spectrum(J)}
    out['jac_conference'] = res

    C = paley(5); n = 6
    ph = np.array(list(it.product(range(4), repeat=n - 1)))
    ph = np.hstack([np.zeros((len(ph), 1), int), ph]) * (np.pi / 2)
    cosd = np.cos(ph[:, :, None] - ph[:, None, :])
    W = 0.5 * np.einsum('kij,ij->k', cosd, C)
    th = []
    for beta in (0.1, 0.7, 2.0):
        w = np.exp(beta * (W - W.max())); w /= w.sum()
        R = np.einsum('k,kij->ij', w, cosd)
        alpha = (R * C).sum() / (n * (n - 1))
        P = np.linalg.inv(R); off = ~np.eye(n, dtype=bool)
        th.append({'beta': beta, 'R_equals_I_plus_alpha_C': bool(np.allclose(R, np.eye(n) + alpha * C, atol=1e-12)),
                   'alpha': round(float(alpha), 6), 'alpha_positive': bool(alpha > 0),
                   'precision_offdiag_sign_is_minus_C': bool(np.all(np.sign(P[off]) == -C[off]))})
    out['thermal_n6'] = {'grid_configs': int(len(ph)), 'betas': th}

    et = {}
    for name, S in (('conference6', paley(5)), ('conference10', paley(9)), ('regular_two_graph16', rook16())):
        J, N = jac_projected(S)
        et[name] = {'seidel_eigenvalues': sorted(set(float(x) for x in np.round(np.linalg.eigvalsh(S), 6))),
                    'scaled_spectrum': spectrum(J, N)}
    out['etf_projected'] = et
    return out


if __name__ == '__main__':
    text = json.dumps(main(), indent=1, sort_keys=True) + '\n'
    if len(sys.argv) == 3 and sys.argv[1] == '--check':
        ok = open(sys.argv[2]).read() == text
        print('OK' if ok else 'DRIFT'); sys.exit(0 if ok else 1)
    sys.stdout.write(text)
