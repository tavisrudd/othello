#!/usr/bin/env python3
"""C1404: exact certificates for the order-26 hypotheses H1-H3 (report section 13).

Everything here is exact (SymPy rationals, DomainMatrix ranks over QQ, SymPy Groebner bases).  Two
steps call Singular (char 0) because SymPy's Groebner engine is too slow for them:
  * ideal-membership certificates y_k^N = sum h_j f_j for the rank-<=1 ideals of H2 / H3b; Singular
    only *finds* the cofactors h_j, and every identity is re-expanded and checked in SymPy here;
  * the Hilbert dimension and degree of the vertex zero-cone ideal (dim 3, degree 52), which is
    recorded as a Singular output (cross-checked in characteristic 32003), not re-verified in SymPy.

Model.  Points of AG(2,5) are (i,j), index 5i+j, apex = coordinate 0 of the 26.  Square directions are
the forms i, j, i+j (rows, columns, diagonals); the model conference matrix is checked equal to the
c1404_lib Paley matrix under an explicit permutation.  Vertex sigma = rows 0,1 negative (a union of
two parallel lines); by the transitivity certified in c1404_atlas26.json one vertex suffices.
Vertex cone in ridge coordinates: L = A_i + B_j + C_{i+j} (zero-sum A,B,C; 12 parameters, the
coefficients of ridge_basis()), Z = {L : sigma*L^2 has zero sum on every nonsquare line},
ker dG_L = {M : sigma*L*M has zero sum on every nonsquare line} (Nmat).  The ray to another state
s' is L = (sigma - s')/2.

Usage (from notes/C1404/):  python3 -B c1404_exact26.py --out c1404_exact26.json   (about an hour)
                            python3 -B c1404_exact26.py --check c1404_exact26.json
Environment: nix shell --impure --expr 'with import <nixpkgs> {}; python3.withPackages (p: [p.numpy
p.sympy])' plus `nix shell nixpkgs#singular` reachable on PATH via `nix` (called as a subprocess).
"""
from __future__ import annotations
import argparse, itertools as it, json, os, random, re, subprocess, sys, tempfile
from collections import Counter
import sympy as sp
from sympy import QQ
from sympy.polys.matrices import DomainMatrix

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
P = 5
PTS = [(i, j) for i in range(P) for j in range(P)]
SQF = [(1, 0), (0, 1), (1, 1)]
NSF = [(1, 4), (1, 2), (1, 3)]
NSLINES = [[x for x, (i, j) in enumerate(PTS) if (a * i + b * j) % P == c] for (a, b) in NSF for c in range(P)]
SING = ['nix', 'shell', 'nixpkgs#singular', '--command', 'Singular', '-q']
SIG = [-1 if i < 2 else 1 for (i, j) in PTS]
N26 = 26


# ---------------------------------------------------------------- exact linear algebra helpers
def _q(v):
    v = sp.Rational(v)
    return QQ(int(v.p), int(v.q))


def rank(rows):
    if not rows or not rows[0]:
        return 0
    return DomainMatrix([[_q(v) for v in r] for r in rows], (len(rows), len(rows[0])), QQ).rank()


def model_C():
    C = [[0] * N26 for _ in range(N26)]
    for x in range(25):
        C[0][x + 1] = C[x + 1][0] = 1
    for x, (i, j) in enumerate(PTS):
        for y, (k, l) in enumerate(PTS):
            if x != y:
                d = ((k - i) % P, (l - j) % P)
                C[x + 1][y + 1] = 1 if any((a * d[0] + b * d[1]) % P == 0 for (a, b) in SQF) else -1
    return C


def ridge_basis():
    return [[(1 if (a * i + b * j) % P == t else 0) - (1 if (a * i + b * j) % P == 0 else 0) for (i, j) in PTS]
            for (a, b) in SQF for t in range(1, P)]


B12 = ridge_basis()


def Nmat(L, sig=SIG):
    return [[sum(sig[x] * L[x] * Bk[x] for x in l) for Bk in B12] for l in NSLINES]


def kerdim(L):
    return 12 - rank(Nmat(L))


def model_states():
    from c1404_lib import paley, field
    Cm, Cl = model_C(), paley(5, 2).tolist()
    els, sq, _ = field(5, 2)
    sqd = [d for d in [(1, b) for b in range(5)] + [(0, 1)] if d in sq]
    f1, f2, f3 = [(d[1] % 5, (-d[0]) % 5) for d in sqd]
    al, be = [(a, b) for a in range(1, 5) for b in range(1, 5)
              if all((a * f1[k] + b * f2[k] - f3[k]) % 5 == 0 for k in range(2))][0]
    perm = [0] * N26
    for idx, x in enumerate(els):
        perm[1 + idx] = 1 + 5 * ((al * (f1[0] * x[0] + f1[1] * x[1])) % 5) + ((be * (f2[0] * x[0] + f2[1] * x[1])) % 5)
    assert sorted(perm) == list(range(N26))
    assert all(Cl[a][b] == Cm[perm[a]][perm[b]] for a in range(N26) for b in range(N26))
    atlas = json.load(open(os.path.join(HERE, 'c1404_atlas26.json')))
    S = []
    for neg in atlas['exact']['binary_states_negative_sets']:
        v = [1] * N26
        for j in neg:
            v[perm[1 + j]] = -1
        assert all(sum(Cm[a][b] * v[b] for b in range(N26)) == 5 * v[a] for a in range(N26))
        S.append(v[1:])
    assert len({tuple(s) for s in S}) == 130 and SIG in S
    return S, perm


# ---------------------------------------------------------------- Singular helpers
def _run_singular(prog):
    fd, fn = tempfile.mkstemp(suffix='.sing')
    with os.fdopen(fd, 'w') as f:
        f.write(prog)
    try:
        return subprocess.run(SING + [fn], capture_output=True, text=True, timeout=7200).stdout
    finally:
        os.unlink(fn)


def _sing_poly(p):
    return str(sp.expand(p)).replace('**', '^')


def power_certificate(polys, vs, maxN=8):
    """Find, with Singular, cofactors h with v^N = sum h_j f_j for every variable v; verify in SymPy.
    Returns {var: N}.  All N finite <=> the complex zero set of the ideal is the origin only."""
    polys = [sp.Poly(p, *vs).clear_denoms()[1].as_expr() for p in polys]
    prog = f"ring r=0,({','.join(map(str, vs))}),dp;\noption(redSB);\nideal I={','.join(map(_sing_poly, polys))};\nideal G=std(I);\n"
    for v in vs:
        prog += (f"int N; for(N=1;N<={maxN};N++){{ if(reduce({v}^N,G)==0){{break;}} }}\n\"POW {v}\"; N;\n"
                 f"if(N<={maxN}){{ matrix T=lift(I,ideal({v}^N)); int j; for(j=1;j<=ncols(I);j++){{ \"COF\"; string(T[j,1]); }} kill T; kill j; }}\nkill N;\n")
    out = [l for l in _run_singular(prog + "quit;\n").splitlines() if l.strip()]
    loc = {str(v): v for v in vs}
    res, i = {}, 0
    while i < len(out):
        m = re.match(r'POW (\S+)', out[i])
        if not m:
            i += 1
            continue
        v, Np = loc[m.group(1)], int(out[i + 1])
        i += 2
        cofs = []
        while i < len(out) and out[i] == 'COF':
            cofs.append(sp.sympify(out[i + 1].replace('^', '**'), locals=loc))
            i += 2
        if Np > maxN:
            res[str(v)] = None
            continue
        assert len(cofs) == len(polys)
        assert sp.expand(sum(c * p for c, p in zip(cofs, polys)) - v ** Np) == 0, 'cofactor identity fails'
        res[str(v)] = Np
    return res


def minimal_primes(polys, vs):
    polys = [sp.Poly(p, *vs).clear_denoms()[1].as_expr() for p in polys]
    prog = (f"ring r=0,({','.join(map(str, vs))}),dp;\nLIB \"primdec.lib\";\nideal I={','.join(map(_sing_poly, polys))};\n"
            "list P=minAssGTZ(I);\nint k; for(k=1;k<=size(P);k++){ ideal S=std(P[k]); \"COMP \"+string(dim(S))+\" \"+string(mult(S)); kill S; }\nquit;\n")
    return sorted(tuple(map(int, l.split()[1:3])) for l in _run_singular(prog).splitlines() if l.startswith('COMP'))


def hilbert_dim_degree(char):
    X = sp.symbols('a1 a2 a3 a4 b1 b2 b3 b4 c1 c2 c3 c4')
    L = [sum(X[k] * B12[k][x] for k in range(12)) for x in range(25)]
    polys = [sp.expand(sum(SIG[x] * L[x] ** 2 for x in l)) for l in NSLINES]
    prog = (f"ring r={char},({','.join(map(str, X))}),dp;\nideal I={','.join(map(_sing_poly, polys))};\n"
            "ideal G=slimgb(I);\n\"DIM\"; dim(G); \"MULT\"; mult(G);\nquit;\n")
    out = [l.strip() for l in _run_singular(prog).splitlines() if l.strip()]
    return int(out[out.index('DIM') + 1]), int(out[out.index('MULT') + 1])


def residual_slice():
    """Generic real codim-3 slice of the vertex cone (2 random linear forms = 0, 1 = 1): a 0-dim scheme.
    Singular: reduced std, vdim, FGLM to lex; SymPy: factor the univariate lex element over Q and count
    real roots per factor (exact, Sturm)."""
    X = sp.symbols('a1 a2 a3 a4 b1 b2 b3 b4 c1 c2 c3 c4')
    L = [sum(X[k] * B12[k][x] for k in range(12)) for x in range(25)]
    polys = [sp.expand(sum(SIG[x] * L[x] ** 2 for x in l)) for l in NSLINES]
    lin = ['3*a1-2*a2+a3+5*a4-b1+4*b2-3*b3+b4+2*c1-c2+3*c3-4*c4', 'a1+4*a2-3*a3+a4+2*b1-b2+b3-5*b4+c1+3*c2-2*c3+c4',
           '2*a1+a2+a3-a4+3*b1+b2-2*b3+b4-c1+c2+c3+2*c4-1']
    vs = ','.join(map(str, X))
    prog = (f"ring r=0,({vs}),dp;\nideal J={','.join(map(_sing_poly, polys))},{','.join(lin)};\noption(redSB);\n"
            f"ideal S=std(J);\n\"VDIM\"; vdim(S);\nring rl=0,({vs}),lp;\nideal L=fglm(r,S);\n\"UNI\"; string(L[1]);\nquit;\n")
    out = [l.strip() for l in _run_singular(prog).splitlines() if l.strip()]
    vdim = int(out[out.index('VDIM') + 1])
    c4 = X[-1]
    f = sp.Poly(sp.sympify(out[out.index('UNI') + 1].replace('^', '**')), c4)
    facs = sorted((sp.Poly(g, c4).degree(), e, len(sp.real_roots(sp.Poly(g, c4)))) for g, e in sp.factor_list(f.as_expr())[1])
    return {'slice_forms': lin, 'vdim': vdim, 'univariate_degree': f.degree(),
            'factors_degree_multiplicity_realroots': sorted(Counter(facs).items())}


# ---------------------------------------------------------------- vertex cone pieces
def ray(T):
    return [SIG[x] * (1 if x in T else 0) for x in range(25)]


def enumerate_pieces(Ts, kd):
    Tset = set(Ts)
    flats = []
    for a, b in it.combinations(range(len(Ts)), 2):
        if Ts[a] & Ts[b] or Ts[a] | Ts[b] not in Tset:
            continue
        for c in range(b + 1, len(Ts)):
            if not Ts[c] & (Ts[a] | Ts[b]) and all(u in Tset for u in (Ts[a] | Ts[c], Ts[b] | Ts[c], Ts[a] | Ts[b] | Ts[c])):
                flats.append((a, b, c))
    # hexagon cones: 6-block partitions {X_1,X_2,X_3, N_1,N_2, {x}} of the 26 coordinates whose 9 cuts
    # X_a+{x} (fully degenerate, 6-sided) and X_a+N_c (10-sided) are all binary rays; then check exactly
    # that Z restricted to the 4-dim span is a single quadric cone.
    small = []
    for T in Ts:
        T26 = frozenset(x + 1 for x in T)
        small.append(T26 if len(T26) <= 13 else frozenset(range(N26)) - T26)
    sides = {sd: k for k, sd in enumerate(small)}
    deg = [k for k in range(len(Ts)) if len(small[k]) == 6]
    y = sp.symbols('y1:5')
    hexes = set()
    for d1, d2, d3 in it.combinations(deg, 3):
        X1, X2, X3 = small[d1], small[d2], small[d3]
        core = X1 & X2 & X3
        if len(core) != 1 or len(X1 & X2) != 1 or len(X1 & X3) != 1 or len(X2 & X3) != 1:
            continue
        Xs = [X - core for X in (X1, X2, X3)]
        rest = frozenset(range(N26)) - X1 - X2 - X3
        Ns = sorted({frozenset(small[k] - Xs[0]) for k in range(len(Ts))
                     if len(small[k]) == 10 and Xs[0] <= small[k] and small[k] - Xs[0] <= rest}, key=sorted)
        if len(Ns) != 2 or Ns[0] | Ns[1] != rest or Ns[0] & Ns[1]:
            continue
        members = [d1, d2, d3]
        for Xa in Xs:
            for Nc in Ns:
                members.append(sides.get(Xa | Nc, -1))
        if -1 in members:
            continue
        mem = tuple(sorted(members))
        Bv = []
        for k in mem:
            if rank(Bv + [ray(Ts[k])]) > len(Bv):
                Bv.append(ray(Ts[k]))
        assert len(Bv) == 4
        L = [sum(y[a] * Bv[a][x] for a in range(4)) for x in range(25)]
        qs = [sp.Poly(sp.expand(sum(SIG[x] * L[x] ** 2 for x in l)), *y) for l in NSLINES]
        mons = sorted({m for q in qs for m in q.monoms()})
        assert rank([[q.coeff_monomial(m) for m in mons] for q in qs]) == 1
        hexes.add(mem)
    return flats, sorted(hexes)


def _minor_polys(N, count, seed):
    rnd, out = random.Random(seed), []
    while len(out) < count:
        r, c = sorted(rnd.sample(range(N.rows), 7)), sorted(rnd.sample(range(N.cols), 7))
        m = sp.expand(N.extract(r, c).det(method='berkowitz'))
        if m != 0:
            out.append(m)
    return out


def _zero_dim_solutions(polys, vs):
    if all(p == 0 for p in polys):
        raise AssertionError('minors vanish identically on a chart')
    G = sp.groebner(polys, *vs, order='lex')
    if list(G) == [1]:
        return []
    assert G.is_zero_dimensional, 'common zero set of the chosen minors is not finite'
    x0, x1 = vs
    uni = [g for g in G.exprs if not g.has(x0)]
    assert len(uni) == 1
    sols = []
    for f, _ in sp.factor_list(uni[0], x1)[1]:
        if sp.degree(f, x1) != 1:
            assert not sp.real_roots(sp.Poly(f, x1)), ('irrational real root', f)
            sols.append(('nonreal', None))
            continue
        r = sp.solve(f, x1)[0]
        rest = [sp.expand(g.subs(x1, r)) for g in G.exprs if g.has(x0)]
        gg = sp.gcd_list([q for q in rest if q != 0]) if any(q != 0 for q in rest) else None
        assert gg is not None
        for f0, _ in sp.factor_list(gg, x0)[1]:
            if sp.degree(f0, x0) != 1:
                assert not sp.real_roots(sp.Poly(f0, x0)), ('irrational real root', f0)
                sols.append(('nonreal', None))
                continue
            sols.append((sp.solve(f0, x0)[0], r))
    return sols


def flat_strata(F, Ts):
    """Points of P^2 (complex included) where all chosen 7x7 minors vanish, with exact kernel dims."""
    t = sp.symbols('t1:4')
    Ls = [ray(Ts[k]) for k in F]
    L = [sum(t[a] * Ls[a][x] for a in range(3)) for x in range(25)]
    assert all(sp.expand(sum(SIG[x] * L[x] ** 2 for x in l)) == 0 for l in NSLINES)
    N = sp.Matrix(Nmat(L))
    polys = _minor_polys(N, 6, 1)
    while True:
        try:
            pts = [s + (1,) for s in _zero_dim_solutions([p.subs(t[2], 1) for p in polys], t[:2])]
            break
        except AssertionError:
            assert len(polys) < 60, ('rank<=6 along a curve?', sp.factor(sp.gcd_list(polys)))
            polys += _minor_polys(N, 6, len(polys) + 1)
    g = [sp.expand(p.subs({t[2]: 0, t[1]: 1})) for p in polys]
    if any(q != 0 for q in g):
        gg = sp.Poly(sp.gcd_list([q for q in g if q != 0]), t[0])
        pts += [(r, 1, 0) for r in sp.roots(gg)] if gg.degree() > 0 else []
    else:
        raise AssertionError('minors vanish on the line t3=0')
    if all(p.subs({t[0]: 1, t[1]: 0, t[2]: 0}) == 0 for p in polys):
        pts.append((1, 0, 0))
    out = []
    for pt in pts:
        if 'nonreal' in pt or not all(sp.im(v) == 0 for v in pt):
            out.append(['nonreal', None])
            continue
        out.append([[str(v) for v in pt], 12 - rank(N.subs(dict(zip(t, pt))).tolist())])
    return sorted(out, key=str)


def hexagon_strata(ks, Ts):
    """Hexagon cone: rational parametrisation through two disjoint lines of one ruling, then as for flats."""
    rays = [ray(Ts[k]) for k in ks]
    bil = lambda u, v, l: sum(SIG[x] * u[x] * v[x] for x in l)
    l0 = next(l for l in NSLINES if any(bil(r, r2, l) != 0 for r in rays for r2 in rays))
    pairs = [(a, b) for a, b in it.combinations(range(9), 2) if all(bil(rays[a], rays[b], l) == 0 for l in NSLINES)]
    a, b, c, d = next(p + q for p, q in it.combinations(pairs, 2) if rank([rays[i] for i in p + q]) == 4)
    s1, s2, la, mu = sp.symbols('s1 s2 la mu')
    A = [s1 * rays[a][x] + s2 * rays[b][x] for x in range(25)]
    Bb = [bil(A, rays[d], l0) * rays[c][x] - bil(A, rays[c], l0) * rays[d][x] for x in range(25)]
    Pv = [sp.expand(la * A[x] + mu * Bb[x]) for x in range(25)]
    assert all(sp.expand(sum(SIG[x] * Pv[x] ** 2 for x in l)) == 0 for l in NSLINES)
    N = sp.Matrix(Nmat(Pv))
    polys = _minor_polys(N, 6, 3)
    out = []
    for ch1 in (s2, s1):
        for ch2 in (mu, la):
            sub = {ch1: 1, ch2: 1}
            if ch1 == s1:
                sub[s2] = 0
            if ch2 == la:
                sub[mu] = 0
            fr = [v for v in (s1, s2, la, mu) if v not in sub]
            ps = [sp.expand(p.subs(sub)) for p in polys]
            if len(fr) == 2:
                sols = _zero_dim_solutions(ps, fr)
            elif len(fr) == 1:
                assert any(q != 0 for q in ps)
                gg = sp.Poly(sp.gcd_list([q for q in ps if q != 0]), fr[0])
                sols = [(r,) for r in sp.roots(gg)] if gg.degree() > 0 else []
            else:
                sols = [()] if all(q == 0 for q in ps) else []
            for sol in sols:
                if 'nonreal' in sol:
                    out.append('nonreal'); continue
                full = dict(sub); full.update(zip(fr, sol))
                if not all(sp.im(v) == 0 for v in full.values()):
                    out.append('nonreal'); continue
                if all(sp.expand(v.subs(full)) == 0 for v in Pv):
                    out.append('parametrisation-zero'); continue
                out.append(12 - rank(N.subs(full).tolist()))
    return sorted(out, key=str)


# ---------------------------------------------------------------- level-2 data at a deg ray (vertex shell model)
def minor_span(M, y):
    minors = [sp.expand(M[a, c] * M[b, d] - M[a, d] * M[b, c])
              for a, b in it.combinations(range(M.rows), 2) for c, d in it.combinations(range(M.cols), 2)]
    minors = [q for q in minors if q != 0]
    mons = sorted({mo for q in minors for mo in sp.Poly(q, *y).monoms()})
    rows = [[_q(sp.Poly(q, *y).coeff_monomial(mo)) for mo in mons] for q in minors]
    R, piv = DomainMatrix(rows, (len(rows), len(mons)), QQ).transpose().rref()
    return [minors[i] for i in piv]          # a subset of the minors spanning the same space


def vertex_ray_level2(L):
    Bm = sp.Matrix(B12).T
    N0 = sp.Matrix(Nmat(L))
    ker = N0.nullspace()
    cL = Bm.gauss_jordan_solve(sp.Matrix(L))[0]
    soft, cur = [], sp.Matrix(cL)
    for v in ker:
        if sp.Matrix.hstack(cur, v).rank() > cur.shape[1]:
            cur = sp.Matrix.hstack(cur, v); soft.append(v)
    y = sp.symbols(f'y1:{len(soft) + 1}')
    Pi = sp.Matrix.hstack(*N0.T.nullspace()).T
    Ly = list(Bm * sum((y[a] * soft[a] for a in range(len(soft))), sp.zeros(12, 1)))
    M = (Pi * sp.Matrix(Nmat(Ly)) * sp.Matrix.hstack(*soft)).applyfunc(sp.expand)
    M = M.extract([r for r in range(M.rows) if any(M[r, c] != 0 for c in range(M.cols))], list(range(M.cols)))
    quad = [sp.expand(e) for e in Pi * sp.Matrix([sum(SIG[x] * Ly[x] ** 2 for x in l) for l in NSLINES]) if sp.expand(e) != 0]
    return len(ker), len(soft), M, y, quad


# ---------------------------------------------------------------- arcs (torus, arc lemma)
def arc_blocks(s1, C):
    s0 = [1] + SIG
    s1f = [1] + s1
    Sb = [x for x in range(N26) if s0[x] == s1f[x]]
    Tb = [x for x in range(N26) if s0[x] != s1f[x]]
    Cm = sp.Matrix(C)
    Pm = (sp.eye(N26) - Cm / 5) / 2
    D0 = sp.diag(*s0)
    E = lambda blk: sp.Matrix([[1 if x == b else 0 for b in blk] for x in range(N26)])
    V1 = sp.Matrix.hstack(*(Pm * D0 * E(Sb)).columnspace())
    V2 = sp.Matrix.hstack(*(Pm * D0 * E(Tb)).columnspace())
    ns = sp.Matrix.hstack(V1, -V2).nullspace()
    Icap = sp.Matrix.hstack(*[V1 * v[:V1.shape[1], :] for v in ns])
    F = sp.Matrix.hstack(*Icap.T.nullspace()).T
    k = rank([[C[a][b] for b in Tb] for a in Sb])
    out = {'k': k, 'dim_V1_cap_V2': Icap.shape[1], 'blocks': {}}
    parts = {}
    for name, blk in (('S', Sb), ('T', Tb)):
        A = Pm * D0 * E(blk)
        ker = A.nullspace()
        one = sp.Matrix([1] * len(blk))
        soft, cur = [], one
        for v in ker:
            if sp.Matrix.hstack(cur, v).rank() > cur.shape[1]:
                cur = sp.Matrix.hstack(cur, v); soft.append(E(blk) * v)
        m = len(soft)
        y = sp.symbols(f'y1:{m + 1}') if m else ()
        ys = sum((y[a] * soft[a] for a in range(m)), sp.zeros(N26, 1))
        qv = F * Pm * D0 * sp.Matrix([ys[x] ** 2 for x in range(N26)])
        qs = [sp.expand(e) for e in qv if sp.expand(e) != 0]
        Jy = (F * Pm * D0 * sp.diag(*list(ys)) * sp.Matrix.hstack(*soft)).applyfunc(sp.expand) if m else None
        parts[name] = (m, qs, Jy, y)
        out['blocks'][name] = {'size': len(blk), 'soft_dim': m}
    return out, parts


def arc_kappa(s1, C):
    s0 = [1] + SIG
    s1f = [1] + s1
    Pm = (sp.eye(N26) - sp.Matrix(C) / 5) / 2
    A = Pm * sp.diag(*[sp.I * (s0[x] + sp.I * s1f[x]) for x in range(N26)])
    J = sp.Matrix.vstack(A.applyfunc(sp.re), A.applyfunc(sp.im))
    return N26 - 1 - rank(J.tolist())


# ---------------------------------------------------------------- main build
def build(log=print):
    C = model_C()
    S, perm = model_states()
    oth = [s for s in S if s != SIG]
    Ts = [frozenset(x for x in range(25) if s[x] != SIG[x]) for s in oth]
    gram = [abs(1 + sum(a * b for a, b in zip(SIG, s))) for s in oth]
    res = {'bundle': 'c1404_exact26', 'schema_version': 1, 'model_to_lib_permutation': perm}
    # stabiliser of the vertex = automorphisms of the switched graph
    s0 = [1] + SIG
    A = [[1 if a != b and s0[a] * C[a][b] * s0[b] == -1 else 0 for b in range(N26)] for a in range(N26)]
    auts = []

    def extend(m):
        if len(m) == N26:
            auts.append([m[i] for i in range(N26)]); return
        a = len(m)
        for b in range(N26):
            if b not in m.values() and all(A[a][x] == A[b][m[x]] for x in m):
                m[a] = b; extend(m); del m[a]
    extend({})
    res['vertex_stabiliser_order'] = len(auts)
    cuts = [frozenset([frozenset(x for x in range(N26) if ([1] + s)[x] != s0[x]),
                       frozenset(x for x in range(N26) if ([1] + s)[x] == s0[x])]) for s in oth]
    cidx = {c: k for k, c in enumerate(cuts)}
    orbit_of, orbits = {}, []
    for k in range(129):
        if k in orbit_of:
            continue
        o = sorted({cidx[frozenset(frozenset(g[x] for x in part) for part in cuts[k])] for g in auts})
        for j in o:
            orbit_of[j] = len(orbits)
        orbits.append(o)
    log('stabiliser', len(auts), 'ray orbits', [len(o) for o in orbits])
    # ray table, exact
    kd = [kerdim([(a - b) // 2 for a, b in zip(SIG, s)]) for s in oth]
    for s in oth:
        assert all(sum(SIG[x] * ((SIG[x] - s[x]) // 2) ** 2 for x in l) == 0 for l in NSLINES)
    kap = [arc_kappa(s, C) for s in oth]
    rows, arc_l2 = Counter(), {}
    reps = {}
    for k in range(129):
        o = orbit_of[k]
        if o not in reps:
            reps[o] = k
    for o, k in sorted(reps.items()):
        info, parts = arc_blocks(oth[k], C)
        blocks = {}
        for name, (m, qs, Jy, y) in parts.items():
            entry = {'soft_dim': m}
            if m:
                mons = sorted({mo for q in qs for mo in sp.Poly(q, *y).monoms()})
                entry['independent_quadrics'] = rank([[sp.Poly(q, *y).coeff_monomial(mo) for mo in mons] for q in qs]) if qs else 0
                entry['zero_cone_minimal_primes_dim_deg'] = minimal_primes(qs, y) if qs else [[m, 1]]
            blocks[name] = entry
        arc_l2[o] = {'rep': k, 'k': info['k'], 'dim_V1_cap_V2': info['dim_V1_cap_V2'], 'blocks': blocks}
        log('arc orbit', o, 'gram', gram[k], arc_l2[o])
    for k in range(129):
        rows[(gram[k], arc_l2[orbit_of[k]]['k'], kd[k], kap[k])] += 1
    res['ray_table'] = [{'abs_gram': g, 'k': kk, 'vertex_kernel_dim': a, 'kappa_on_arc': b, 'rays_per_vertex': v,
                         'pairs': 130 * v // 2} for (g, kk, a, b), v in sorted(rows.items())]
    res['ray_orbits'] = [{'size': len(o), 'abs_gram': gram[o[0]], 'arc_level2': arc_l2[i]} for i, o in enumerate(orbits)]
    log('ray table', res['ray_table'])
    # vertex cone pieces
    flats, hexes = enumerate_pieces(Ts, kd)
    res['flats_through_vertex'] = len(flats)
    res['hexagon_cones_through_vertex'] = len(hexes)
    res['isolated_rays'] = sum(1 for v in kd if v == 1)
    res['flat_block_sizes'] = sorted(Counter(tuple(sorted([len(Ts[a]) for a in f])) for f in flats).items())
    fs = [flat_strata(f, Ts) for f in flats]
    res['flat_strata'] = sorted(Counter(json.dumps(sorted(((v if v is not None else 'nonreal') for _, v in s), key=str)) for s in fs).items())
    log('flats', len(flats), res['flat_strata'])
    hs = [hexagon_strata(h, Ts) for h in hexes]
    res['hexagon_strata'] = sorted(Counter(json.dumps(sorted(s, key=str)) for s in hs).items())
    log('hexagons', len(hexes), res['hexagon_strata'])
    # H2 and H3b on orbit representatives of the 13 fully degenerate rays
    deg_orbits = [o for o in orbits if gram[o[0]] == 14]
    res['H2'], res['H3b'] = [], []
    for o in deg_orbits:
        k = o[0]
        L = [(a - b) // 2 for a, b in zip(SIG, oth[k])]
        nk, m, M, y, quad = vertex_ray_level2(L)
        ms = minor_span(M, y)
        pw = power_certificate(ms, y)
        res['H2'].append({'orbit_size': len(o), 'kernel_dim': nk, 'soft_dim': m, 'reduced_rows': M.rows,
                          'minor_span_dim': len(ms), 'powers_in_rank_le1_ideal': pw,
                          'reduced_zero_cone_primes_dim_deg': minimal_primes(quad, y)})
        log('H2', res['H2'][-1])
        info, parts = arc_blocks(oth[k], C)
        (name,) = [n for n, p in parts.items() if p[0] > 0]
        m, qs, Jy, y = parts[name]
        MT = Jy.extract([r for r in range(Jy.rows) if any(Jy[r, c] != 0 for c in range(m))], list(range(m)))
        ms = minor_span(MT, y)
        res['H3b'].append({'orbit_size': len(o), 'soft_block': name, 'soft_dim': m, 'minor_span_dim': len(ms),
                           'powers_in_rank_le1_ideal': power_certificate(ms, y)})
        log('H3b', res['H3b'][-1])
    # Hilbert data of the full vertex cone ideal
    res['vertex_cone_ideal_dim_degree_char0'] = hilbert_dim_degree(0)
    res['vertex_cone_ideal_dim_degree_char32003'] = hilbert_dim_degree(32003)
    res['known_pieces_degree'] = len(flats) * 1 + len(hexes) * 2
    log('hilbert', res['vertex_cone_ideal_dim_degree_char0'], 'known', res['known_pieces_degree'])
    res['residual_slice'] = residual_slice()
    log('slice', res['residual_slice'])
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--out')
    ap.add_argument('--check')
    a = ap.parse_args()
    res = build()
    txt = json.dumps(res, indent=1, sort_keys=True) + '\n'
    if a.check:
        ok = json.load(open(a.check)) == json.loads(txt)
        print('PASS' if ok else 'FAIL: differs from', a.check)
        return 0 if ok else 1
    if a.out:
        open(a.out, 'w').write(txt)
    return 0


if __name__ == '__main__':
    sys.exit(main())
