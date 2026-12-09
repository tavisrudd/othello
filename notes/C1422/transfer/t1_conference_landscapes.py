"""C1422 transfer test T1: binary ground states and arcs of the conference-coupled
Kuramoto landscape at Paley orders 10, 26, 50 (n - 1 a square).
Deps: numpy, sympy.  Exact integer/rational arithmetic except the float rank calls
(integer matrices, tolerance 1e-8) which are cross-checked exactly on representatives."""
import itertools, sys
import numpy as np
import sympy as sp

def field(q):
    """Return (elements, sub, is_square) for F_q, q in {9, 25, 49} = p^2 with i^2 = nonresidue."""
    p = int(round(q ** 0.5)); assert p * p == q
    nr = next(a for a in range(2, p) if all((x * x - a) % p for x in range(p)))
    els = [(a, b) for a in range(p) for b in range(p)]
    def mul(x, y): return ((x[0]*y[0] + nr*x[1]*y[1]) % p, (x[0]*y[1] + x[1]*y[0]) % p)
    squares = {mul(x, x) for x in els if x != (0, 0)}
    def chi(x): return 0 if x == (0, 0) else (1 if x in squares else -1)
    def sub(x, y): return ((x[0]-y[0]) % p, (x[1]-y[1]) % p)
    return els, sub, chi

def paley(q):
    els, sub, chi = field(q)
    n = q + 1
    C = np.zeros((n, n), dtype=np.int64)
    C[0, 1:] = 1; C[1:, 0] = 1
    for i, x in enumerate(els):
        for j, y in enumerate(els):
            C[i+1, j+1] = chi(sub(x, y))
    assert (C == C.T).all() and (C @ C == q * np.eye(n, dtype=np.int64)).all()
    return C

def binary_eigenvectors(C, ell):
    n = C.shape[0]
    M = sp.Matrix((C + ell * np.eye(n, dtype=np.int64)).tolist())
    R, piv = M.rref()
    k = len(piv); assert k == n // 2
    B = np.array(R[:k, :].tolist(), dtype=object)
    den = sp.ilcm(*[sp.Rational(x).q for x in B.flatten()])
    Bi = np.array([[int(sp.Rational(x) * den) for x in row] for row in B], dtype=np.float32)
    # x = s @ B, s in {+-1}^k with s_0 = +1 (pivot coordinates are free signs)
    lo = min(k - 1, 16); hi = k - 1 - lo
    lows = np.array(list(itertools.product((1.0, -1.0), repeat=lo)), dtype=np.float32)
    base_lo = lows @ Bi[1:1+lo]
    out = []
    for hs in itertools.product((1.0, -1.0), repeat=hi):
        off = Bi[0] + (np.array(hs, dtype=np.float32) @ Bi[1+lo:] if hi else 0)
        X = base_lo + off
        ok = (np.abs(X) == den).all(axis=1)
        for idx in np.nonzero(ok)[0]:
            x = np.rint(X[idx] / den).astype(np.int64)
            assert (C @ x == ell * x).all()
            out.append(x)
    return out

def hessian_mid(C, u, v):
    z = np.where(u == v, u.astype(complex), 1j * u)
    G = np.rint(np.real(np.outer(z, z.conj()))).astype(np.int64)
    CG = C * G
    rs = CG.sum(axis=1)
    return np.diag(rs) - CG, rs

def run(q):
    n = q + 1; ell = int(round(q ** 0.5))
    C = paley(q)
    states = binary_eigenvectors(C, ell)
    N = len(states)
    print(f"== order n={n} (Paley q={q}), ell={ell}: binary +ell eigenvectors up to sign: {N}")
    if N == 0: return
    S = np.array(states)
    # agreement up to global sign: distance d and n-d describe the same pair of states mod sign
    D = (n - S @ S.T) // 2
    Dm = np.minimum(D, n - D)
    vals, cnts = np.unique(Dm[np.triu_indices(N, 1)], return_counts=True)
    print("   pair cut sizes min(d, n-d) : count ->", dict(zip(vals.tolist(), cnts.tolist())))
    Pm = (ell * np.eye(n) - C) / (2 * ell)
    done = {}
    for i in range(N):
        for j in range(i + 1, N):
            d = int(Dm[i, j])
            if d in done and done[d][0] >= 40: continue
            u, v = S[i], S[j]
            H, rs = hessian_mid(C, u, v)
            assert (rs == ell).all()
            null_mid = n - np.linalg.matrix_rank(H.astype(float), tol=1e-8)
            Y = np.nonzero(u != v)[0]; Yc = np.nonzero(u == v)[0]
            Rm = C[np.ix_(Y, Yc)]
            h = np.round(np.linalg.svd(Rm.astype(float), compute_uv=False) ** 2 / q, 6)
            hs = tuple(sorted(set(h.tolist())))
            # junction tangent cone at u in the direction of v: nullity of y -> P_-(x0 o y) on W_+ (switched to u = 1)
            Cs = C * np.outer(u, u)
            Pp = (ell * np.eye(n) + Cs) / (2 * ell); Pms = np.eye(n) - Pp
            x0 = (u * v - 1).astype(float)
            J = Pms @ np.diag(x0) @ Pp
            null_j = n // 2 - np.linalg.matrix_rank(J, tol=1e-8)
            key = (null_mid, hs, null_j)
            c, keys = done.get(d, (0, {}))
            keys.setdefault(key, (i, j)); done[d] = (c + 1, keys)
    for d in sorted(done):
        c, keys = done[d]
        for (nm, hs, nj) in sorted(keys):
            rep = keys[(nm, hs, nj)]
            H, _ = hessian_mid(C, S[rep[0]], S[rep[1]])
            exact_null = n - sp.Matrix(H.tolist()).rank()
            print(f"   cut {d}: sampled {c}; mid-arc Hessian nullity {nm} (exact on rep: {exact_null}); "
                  f"distinct cut values h = {hs}; junction-cone nullity along the arc {nj}")
    # tori: pairwise disjoint flip sets Y_a (u and u flipped on Y_a both binary states) give the torus
    # z = u * exp(i tau_a on Y_a) of ground states, since u|_{Y_a} = (u - u^{Y_a})/2 lies in W_+.
    u = S[0]; flips = []
    for j in range(1, N):
        Y = frozenset(np.nonzero(u != S[j])[0].tolist())
        flips += [Y, frozenset(range(n)) - Y]
    flips = sorted({f for f in flips if len(f) <= n // 2}, key=lambda f: (len(f), sorted(f)))
    best = []
    def grow(cur, used, start):
        nonlocal best
        if len(cur) > len(best): best = list(cur)
        for a in range(start, len(flips)):
            if not (flips[a] & used):
                grow(cur + [flips[a]], used | flips[a], a + 1)
    grow([], frozenset(), 0)
    print(f"   at state 0: {len(flips)} flip sets of size <= n/2; largest pairwise disjoint family has "
          f"{len(best)} sets, sizes {sorted(len(b) for b in best)} -> a torus of ground states of dimension {len(best)}")
    if len(best) > 1:
        tau = np.array([0.7, 1.9, 2.6, 4.1, 5.3, 0.3, 3.3][:len(best)])
        z = u.astype(complex)
        for a, Y in enumerate(best):
            z[list(Y)] *= np.exp(1j * tau[a])
        print(f"   check: max |C z - ell z| at a generic torus point = {np.abs(C @ z - ell * z).max():.2e}")
        G = np.real(np.outer(z, z.conj())); CG = C * G
        Hn = np.diag(CG.sum(axis=1)) - CG
        ev = np.linalg.eigvalsh(Hn)
        print(f"   Hessian at that point: {int((np.abs(ev) < 1e-8).sum())} zero eigenvalues (including global phase), min eigenvalue {ev.min():.2e}")
    print(f"   soft dimension at a binary state (n/2 - 1) = {n//2 - 1}; "
          f"predicted exponents if the quartic is nondegenerate: mass eps^({n//2}/2 + {n//2-1}/4), "
          f"time eps^(-{(n//2 - 1 + 2)}/4)")

for q in [int(a) for a in sys.argv[1:]] or [9, 25]:
    run(q)
