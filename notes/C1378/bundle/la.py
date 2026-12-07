"""C1378: linear algebra over F_7 of the fixed-line system for the odd coset, written from
papers/sym5-griffiths-density/appendix-certificate.tex (forms I_0, m_{g,i}, D, the idempotent
c, the space L) with tau_g = wedge^2(g^-1|W_x + p g^-1|W_y), g outside A_5.  Standard
library only; shares no code with the paper's package or with notes/C1377/conjugate.

  python3 la.py spans                 rank of the forms m_{g,i} and "D in their span", for the
                                      odd coset and for A_5, for p = 2..6 mod 7
  python3 la.py shapes                N as a linear form in the three row parameters
  python3 la.py solve OUTDIR P T NEG  N and l_S from OUTDIR/fixed-P-T-NEG-<rep>.json
"""
import itertools
import json
import sys

ELL = 7
LAB = [-1, 0, 1, 4, 2, 3]  # labels 0..5 = points (oo, 0, 1, 4, 2, 3) of P^1(F_5)


def mobius(m, z):
    a, b, c, d = m
    if z == -1:
        return -1 if c % 5 == 0 else a * pow(c, -1, 5) % 5
    den = (c * z + d) % 5
    return -1 if den == 0 else (a * z + b) * pow(den, -1, 5) % 5


def groups():
    even, odd = set(), set()
    for m in itertools.product(range(5), repeat=4):
        det = (m[0] * m[3] - m[1] * m[2]) % 5
        if det:
            g = tuple(LAB.index(mobius(m, z)) for z in LAB)
            (even if det in (1, 4) else odd).add(g)
    assert len(even) == 60 and len(odd) == 60
    return sorted(even), sorted(odd)


A5, ODD = groups()


def comp(g, h):
    return tuple(g[h[i]] for i in range(6))


def inv(g):
    w = [0] * 6
    for i in range(6):
        w[g[i]] = i
    return tuple(w)


def rho(h):
    """Matrix of h on W in the basis w_i = e_i - e_5: w_i -> w_{h(i)} - w_{h(5)}, w_5 = 0."""
    M = [[0] * 5 for _ in range(5)]
    for i in range(5):
        if h[i] < 5:
            M[h[i]][i] += 1
        if h[5] < 5:
            M[h[5]][i] -= 1
    return M


def block(Mx, My, scale=1):
    M = [[0] * 10 for _ in range(10)]
    for i in range(5):
        for j in range(5):
            M[i][j] = Mx[i][j] % ELL
            M[5 + i][5 + j] = scale * My[i][j] % ELL
    return M


PAIRS = list(itertools.combinations(range(10), 2))
PIDX = {pr: i for i, pr in enumerate(PAIRS)}


def wedge2(M):
    """Matrix of wedge^2 M: column (c,d) holds the image of e_c ^ e_d."""
    out = [[0] * 45 for _ in range(45)]
    for ci, (c, d) in enumerate(PAIRS):
        for ri, (a, b) in enumerate(PAIRS):
            out[ri][ci] = (M[a][c] * M[b][d] - M[a][d] * M[b][c]) % ELL
    return out


def matmul(A, B):
    n, m, k = len(A), len(B[0]), len(B)
    return [[sum(A[i][l] * B[l][j] for l in range(k)) % ELL for j in range(m)] for i in range(n)]


def transpose(A):
    return [list(r) for r in zip(*A)]


def rref(rows, ncols):
    rows = [list(r) for r in rows]
    piv, r = [], 0
    for c in range(ncols):
        k = next((i for i in range(r, len(rows)) if rows[i][c] % ELL), None)
        if k is None:
            continue
        rows[r], rows[k] = rows[k], rows[r]
        iv = pow(rows[r][c], -1, ELL)
        rows[r] = [x * iv % ELL for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c] % ELL:
                f = rows[i][c]
                rows[i] = [(x - f * y) % ELL for x, y in zip(rows[i], rows[r])]
        piv.append(c)
        r += 1
    return rows[:r], piv


def inverse(A):
    n = len(A)
    R, piv = rref([list(A[i]) + [int(i == j) for j in range(n)] for i in range(n)], n)
    assert piv == list(range(n)), "singular"
    return [row[n:] for row in R]


def omega(a, b):
    if a < 5 <= b:
        return int(a == b - 5) + 1
    if b < 5 <= a:
        return -(int(b == a - 5) + 1)
    return 0


def gram_I0():
    G = [[0] * 45 for _ in range(45)]
    for i, (a1, a2) in enumerate(PAIRS):
        for j, (a3, a4) in enumerate(PAIRS):
            G[i][j] = (omega(a1, a2) * omega(a3, a4) - omega(a1, a3) * omega(a2, a4)
                       + omega(a1, a4) * omega(a2, a3)) % ELL
    return G


def wedge(u, v):
    """Product of two elements of the exterior algebra, dicts {sorted tuple: coeff}."""
    out = {}
    for ka, ca in u.items():
        sa = set(ka)
        for kb, cb in v.items():
            if sa & set(kb):
                continue
            seq = list(ka + kb)
            sign = 1
            for i in range(len(seq)):  # insertion sort, counting transpositions
                j = i
                while j > 0 and seq[j - 1] > seq[j]:
                    seq[j - 1], seq[j] = seq[j], seq[j - 1]
                    sign = -sign
                    j -= 1
            key = tuple(seq)
            out[key] = (out.get(key, 0) + sign * ca * cb) % ELL
    return {k: c for k, c in out.items() if c}


E32 = [I + tuple(5 + j for j in J) for I in itertools.combinations(range(5), 3)
       for J in itertools.combinations(range(5), 2)]
EIDX = {e: i for i, e in enumerate(E32)}


def to_vec(elt):
    v = [0] * 100
    for k, c in elt.items():
        if k in EIDX:
            v[EIDX[k]] = c % ELL
    return v


def nfix(h):
    return sum(h[i] == i for i in range(6))


def c_coeff(h):
    return (int(h == tuple(range(6))) - (1 + 5 * (nfix(h) - 1)) * pow(60, -1, ELL)) % ELL


class Setup:
    def __init__(self):
        I0 = gram_I0()
        self.rank_I0 = len(rref(I0, 45)[0])
        self.I0inv = inverse(I0)
        C2 = [[0] * 45 for _ in range(45)]
        for h in A5:
            ch = c_coeff(h)
            if ch:
                W2 = wedge2(block(rho(h), rho(h)))
                C2 = [[(C2[i][j] + ch * W2[i][j]) % ELL for j in range(45)] for i in range(45)]
        assert matmul(C2, C2) == C2, "c is not an idempotent on wedge^2 V"
        self.C2 = C2
        # A_5-invariant forms on the (3,2)-component: rows of the averaging projector
        P = [[0] * 100 for _ in range(100)]
        for h in A5:
            M = block(rho(h), rho(h))
            cols = [{(a,): M[a][c] for a in range(10) if M[a][c]} for c in range(10)]
            for j, e in enumerate(E32):
                img = {(): 1}
                for idx in e:
                    img = wedge(img, cols[idx])
                for k, cf in img.items():
                    P[EIDX[k]][j] = (P[EIDX[k]][j] + cf) % ELL
        i60 = pow(60, -1, ELL)
        P = [[x * i60 % ELL for x in row] for row in P]
        assert matmul(P, P) == P
        self.forms, _ = rref(P, 100)  # basis of L (row vectors), in reduced echelon form
        self.dimL = len(self.forms)
        Dv = {}
        for I in itertools.combinations(range(5), 3):
            J = tuple(j for j in range(5) if j not in I)
            perm = list(I + J)
            sign = 1
            for a in range(5):
                for b in range(a + 1, 5):
                    if perm[a] > perm[b]:
                        sign = -sign
            Dv[I + tuple(5 + j for j in J)] = sign % ELL
        self.D = self.coords(to_vec(Dv))

    def coords(self, vec):
        return [sum(f[i] * vec[i] for i in range(100)) % ELL for f in self.forms]

    def m_forms(self, g, p):
        """[m_{g,0}, ..., m_{g,4}] as vectors of values on the basis of L."""
        gi = inv(g)
        T2 = wedge2(block(rho(gi), rho(gi), p % ELL))
        Kc = matmul(self.I0inv, transpose(matmul(T2, self.C2)))
        w4 = {}
        for a in range(45):
            for b in range(45):
                if Kc[a][b]:
                    for k, cf in wedge({PAIRS[a]: 1}, {PAIRS[b]: Kc[a][b]}).items():
                        w4[k] = (w4.get(k, 0) + cf) % ELL
        return [self.coords(to_vec(wedge({(i,): 1}, w4))) for i in range(5)]


def span_info(S, group, p):
    rows = [m for g in group for m in S.m_forms(g, p)]
    R, _ = rref(rows, S.dimL)
    R2, _ = rref(rows + [S.D], S.dimL)
    return {"rank": len(R), "D_in_span": len(R2) == len(R)}


def spans():
    S = Setup()
    out = {"rank_I0": S.rank_I0, "dim_L": S.dimL, "D": S.D, "by_p_mod_7": {}}
    for p in range(2, 7):
        out["by_p_mod_7"][str(p)] = {"odd_coset": span_info(S, ODD, p), "A5": span_info(S, A5, p)}
    return out


def extend(rep_logs):
    """chi(Tr sigma_{k g k^-1, i}) = chi(Tr sigma_{g, k^-1 i}) - chi(Tr sigma_{g, k^-1 5})."""
    out, conflicts = {}, 0
    for g, row in rep_logs.items():
        src = list(row) + [0]
        for k in A5:
            ki = inv(k)
            vec = [(src[ki[i]] - src[ki[5]]) % ELL for i in range(5)]
            c = comp(comp(k, g), ki)
            if c in out and out[c] != vec:
                conflicts += 1
            out.setdefault(c, vec)
    assert set(out) == set(ODD), "the representatives do not cover the odd coset"
    return out, conflicts


def solve(outdir, p, t, neg):
    S = Setup()
    reps = {}
    for rep in ("014532", "104523", "123450"):
        d = json.load(open(f"{outdir}/fixed-{p}-{t}-{neg}-{rep}.json"))
        assert d["fixed_lines"] == d["lefschetz"] and d["log"] is not None
        reps[tuple(int(c) for c in rep)] = d["log"]
    logs, conflicts = extend(reps)
    rows, rhs = [], []
    for g in ODD:
        m = S.m_forms(g, p)
        for i in range(5):
            b = sum(c_coeff(h) * logs[comp(h, g)][i] for h in A5) % ELL
            rows.append(m[i])
            rhs.append(b)
    R, piv = rref([r + [b] for r, b in zip(rows, rhs)], S.dimL + 1)
    consistent = S.dimL not in piv
    rank = len([c for c in piv if c < S.dimL])
    out = {"p": p, "t": t, "neg": neg, "equations": len(rows), "rank_m": rank, "dim_L": S.dimL,
           "consistent": consistent, "conjugation_conflicts": conflicts,
           "b_nonzero": sum(1 for b in rhs if b), "D": S.D,
           "D_in_span": span_info(S, ODD, p)["D_in_span"], "l_S": None, "N": None}
    if consistent and out["D_in_span"]:
        # a particular solution (free coordinates 0); N = l(D) does not depend on the choice
        # because D lies in the span of the forms m_{g,i}
        lS = [0] * S.dimL
        for i, c in enumerate(piv):
            lS[c] = R[i][S.dimL]
        out["l_S"] = lS if rank == S.dimL else None
        out["N"] = sum(x * y for x, y in zip(lS, S.D)) % ELL
        out["theta_over_gamma2"] = out["N"] * pow(10, -1, ELL) % ELL
    return out


SHAPES = {(0, 1, 4, 5, 3, 2): [1, 1, 2, 2, 0], (1, 0, 4, 5, 2, 3): [1, 0, 1, 1, 0],
          (1, 2, 3, 4, 5, 0): [1, 0, 1, 0, 1]}


def odd_action(S, g):
    """3x3 matrix M with (l_k o wedge^5 rho(g^-1)) = sum_j M[k][j] l_j on the basis l_k of L."""
    gi = inv(g)
    Mv = block(rho(gi), rho(gi))
    cols = [{(a,): Mv[a][c] for a in range(10) if Mv[a][c]} for c in range(10)]
    P = [[0] * 100 for _ in range(100)]
    for j, e in enumerate(E32):
        img = {(): 1}
        for idx in e:
            img = wedge(img, cols[idx])
        for k, cf in img.items():
            P[EIDX[k]][j] = cf % ELL
    _, piv = rref(S.forms, 100)
    M = []
    for f in S.forms:
        fP = [sum(f[i] * P[i][j] for i in range(100)) % ELL for j in range(100)]
        co = [fP[c] for c in piv]
        assert fP == [sum(co[k] * S.forms[k][j] for k in range(len(piv))) % ELL for j in range(100)]
        M.append(co)
    return M


def swap_symmetry(S):
    """Constraint of audit.md 4.5: l_S o wedge^5 rho(gamma^-1) = -l_S for gamma odd.  Returns the
    space L^- of coefficient vectors lam with lam M = -lam, where M = odd_action."""
    Ms = [odd_action(S, g) for g in ODD[:3]]
    assert Ms[0] == Ms[1] == Ms[2], "the odd coset does not act on L through one involution"
    M = Ms[0]
    n = S.dimL
    assert matmul(M, M) == [[int(i == j) for j in range(n)] for i in range(n)]

    def eig(sign):
        # lam (M - sign) = 0  <=>  (M - sign)^T lam^T = 0
        A = [[(M[j][i] - sign * int(i == j)) % ELL for j in range(n)] for i in range(n)]
        R, piv = rref(A, n)
        free = [c for c in range(n) if c not in piv]
        basis = []
        for f in free:
            v = [0] * n
            v[f] = 1
            for i, c in enumerate(piv):
                v[c] = (-R[i][f]) % ELL
            basis.append(v)
        return basis
    return M, eig(-1), eig(1)


def row_shapes():
    """For each representative g: sigma_i in R(k2) (i = 0..4, sigma_5 = O) satisfies
    sigma_i = sigma_{k^-1 i} - sigma_{k^-1 5} for k in A_5 commuting with g, and the swap
    relation at fixed lines gives Tr sigma_i = sigma_i - sigma_{g i} + sigma_{g 5}.
    Returned: a basis of the possible rows (Tr sigma_i)_i, computed over F_7."""
    out = {}
    for g in SHAPES:
        eqs = []
        for k in A5:
            if comp(comp(k, g), inv(k)) != g:
                continue
            ki = inv(k)
            for i in range(5):
                row = [0] * 5
                row[i] += 1
                if ki[i] < 5:
                    row[ki[i]] -= 1
                if ki[5] < 5:
                    row[ki[5]] += 1
                eqs.append([x % ELL for x in row])
        R, piv = rref(eqs, 5)
        free = [c for c in range(5) if c not in piv]
        rows = []
        for f in free:
            v = [0] * 5
            v[f] = 1
            for i, c in enumerate(piv):
                v[c] = (-R[i][f]) % ELL
            v6 = v + [0]
            rows.append([(v6[i] - v6[g[i]] + v6[g[5]]) % ELL for i in range(5)])
        out["".join(map(str, g))] = {"centralizer_solutions": len(free), "trace_rows": rref(rows, 5)[0],
                                     "shape_used": SHAPES[g]}
    return out


def shapes():
    """The rows of chi(Tr sigma) have the shapes a(1,1,2,2,0), c(1,0,1,1,0), c'(1,0,1,0,1)
    for the three representatives (audit.md, 4.4).  For each p mod 7: the space of
    (l, a, c, c') with m_{g,i}(l) = b_{g,i}(a, c, c') for all odd g and i, and N = l(D) on it
    as a linear form in (a, c, c')."""
    S = Setup()
    Mg, Lminus, Lplus = swap_symmetry(S)
    out = {"odd_action_on_L": Mg, "L_minus": Lminus, "L_plus": Lplus,
           "D_form_on_L_plus_vanishes": all(sum(x * y for x, y in zip(v, S.D)) % ELL == 0 for v in Lplus)}
    for p in range(2, 7):
        cols = []
        for rep, shape in SHAPES.items():
            logs, conflicts = extend({r: (shape if r == rep else [0] * 5) for r in SHAPES})
            assert conflicts == 0
            cols.append([sum(c_coeff(h) * logs[comp(h, g)][i] for h in A5) % ELL
                         for g in ODD for i in range(5)])
        rows = []
        k = 0
        for g in ODD:
            m = S.m_forms(g, p)
            for i in range(5):
                rows.append(m[i] + [(-cols[j][k]) % ELL for j in range(3)])
                k += 1
        R, piv = rref(rows, 6)
        free = [c for c in range(6) if c not in piv]
        basis = []
        for f in free:
            v = [0] * 6
            v[f] = 1
            for i, c in enumerate(piv):
                v[c] = (-R[i][f]) % ELL
            basis.append(v)
        # relations among (a, c, c') on the solution space, and N as a form in (a, c, c')
        par = [b[3:] for b in basis]
        Nv = [sum(x * y for x, y in zip(b[:3], S.D)) % ELL for b in basis]
        rel, _ = rref([list(r) for r in zip(*par)], len(basis)) if basis else ([], [])
        # solve N = n_a a + n_c c + n_c' c' on the span of par
        Rn, pn = rref([pr + [nv] for pr, nv in zip(par, Nv)], 4)
        well_defined = 3 not in pn
        coeffs = [0, 0, 0]
        for i, c in enumerate(pn):
            if c < 3:
                coeffs[c] = Rn[i][3]
        ann, _ = rref(par, 3)
        # l restricted to L^-: rank of the forms there; and the kernel of (a, c, c') -> b
        nl = len(Lminus)
        rank_on_Lminus = len(rref([[sum(r[j] * v[j] for j in range(3)) % ELL for v in Lminus]
                                   for r in rows], nl)[0])
        Rb, pb = rref([[(-x) % ELL for x in r[3:]] for r in rows], 3)
        kerB = []
        for f in [c for c in range(3) if c not in pb]:
            v = [0] * 3
            v[f] = 1
            for i, c in enumerate(pb):
                v[c] = (-Rb[i][f]) % ELL
            kerB.append(v)
        l_in_Lminus = all(
            len(rref(Lminus + [bb[:3]], 3)[0]) == nl for bb in basis if any(bb[3:]) or any(bb[:3]))
        out[str(p)] = {"dim_solutions": len(basis), "parameters_spanned": ann,
                       "rank_of_forms_on_L_minus": rank_on_Lminus,
                       "rank_of_(a,c,c')_to_b": len(pb), "kernel_of_(a,c,c')_to_b": kerB,
                       "every_solution_has_l_in_L_minus_plus_kernel_of_forms": l_in_Lminus,
                       "N_is_function_of_(a,c,c')": well_defined, "N_coefficients_(a,c,c')": coeffs,
                       "N_coefficients_note": "valid on the span of parameters_spanned; coefficients of non-pivot parameters are set to 0"}
    return out


if __name__ == "__main__":
    if sys.argv[1] == "spans":
        res = spans()
    elif sys.argv[1] == "shapes":
        res = {"row_shapes": row_shapes(), "by_p_mod_7": shapes()}
    else:
        res = solve(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]))
    json.dump(res, sys.stdout, indent=1, sort_keys=True)
    sys.stdout.write("\n")
