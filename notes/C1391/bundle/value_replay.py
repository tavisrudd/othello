"""C1391 independent replay of the value N from the printed rows of cert.py.

This is papers/sym5-griffiths-density/verification/value-table/value_table.py with the
coefficient prime read from the environment (CERT_ELL; the variable keeps its old name P7)
and a new main.  Everything above main() is byte-identical to the upstream program apart
from that line, this docstring, the import of os and the removal of its output path; it
shares no code with cert.py and its modules (detector-23 copies).

Usage:  CERT_ELL=l python3 -s value_replay.py cert-P-L-W.json > replay-P-L-W.json

It reads only the rows (chi(sigma_{h,i}))_i of the five class representatives at both
markings from the cert.py output, recomputes N at each marking in the basis
l_0, l_1, l_2 of L, tests the swap relation between the two markings, records N under the
convention variants, and asserts that N agrees with cert.py.  Exit status 0 iff it does
and the swap relation holds for exactly one sign.

Upstream docstring follows.

Readable form of the value N of the certificates at 23 and 47, and the swap check at 23.

Written from the formulas of the appendix "Local classes at good residues" alone, with the
Python standard library; it shares no code with detector-23/, fixed-lines-23/,
cross-check-23/ or conjugate-47/.  Arithmetic is exact, in F_7.

Input: only the printed tables of the propositions on the finite computations at 23 and at
47 (the vectors (chi(sigma_{h,i}))_i for the class representatives).  The program

1. builds A_5 = PSL_2(F_5) and its odd coset in PGL_2(F_5) on the labels 0..5 of
   (inf, 0, 1, 4, 2, 3), the form I_0, the idempotent c, the maps tau_g, and the forms
   m_{g,i} and D on the space L of A_5-invariant forms, in the basis
   l_k(x_I ^ y_J) = det(w_I ^ C^k w_J), k = 0, 1, 2, where C is the sum of the twelve
   elements of A_5 conjugate to z -> z+1, acting on the second exterior power of W;
2. extends the printed tables to all of A_5 (respectively the odd coset), forms b_{g,i},
   solves the 300 equations m_{g,i}(l) = b_{g,i}, chooses a vector v supported on few
   pairs (g, i) with sum v_{g,i} m_{g,i} = D, and computes N = sum v_{g,i} b_{g,i};
3. at 23, tests the relation that the swap relation predicts between the tables at s = 3
   and s = -3: for odd gamma, chi(sigma^(3)_{h,i}) = eps (chi(sigma^(-3)_{h',gamma^-1 i})
   - chi(sigma^(-3)_{h',gamma^-1 5})), h' = gamma^-1 h gamma, for one sign eps.
4. for both certificates, recomputes N under every combination of the conventions that an
   implementation could plausibly get wrong: g or g^-1 in tau_g, p or p^-1 as the scalar on
   W_y (the Frobenius eigenvalue on y), and hg or gh in b_{g,i}; it records N, or that the
   300 equations become unsolvable.  Reversing the sign of D multiplies N by -1.
5. at 23, recomputes N with the entry r of the h3 vector (r, r, r, 0, 0) replaced by each
   r in F_7 (solvability does not depend on r): N = 1 + 3r at both markings, zero only for r = 2.

Run with --check to compare with value-table.json.

Tool choice: Ergodis (native and Evolve) is a solver for discrete optimization, relational
queries and SAT; it has no permutation-group or exterior-algebra arithmetic over F_7, which is
all this program does, so the program uses the Python standard library.
"""
from itertools import combinations, permutations
import json
import os
from pathlib import Path
import sys

P7 = int(os.environ["CERT_ELL"])  # C1391: was the constant 7; the name is kept
HERE = Path(__file__).resolve().parent

# ---------------------------------------------------------------- the group
POINTS = [None, 0, 1, 4, 2, 3]            # label -> point of P^1(F_5); None is infinity
LABEL = {pt: i for i, pt in enumerate(POINTS)}


def mobius(a, b, c, d):
    def act(z):
        if z is None:
            return None if c % 5 == 0 else a * pow(c, -1, 5) % 5
        den = (c * z + d) % 5
        if den == 0:
            return None
        return (a * z + b) * pow(den, -1, 5) % 5
    return tuple(LABEL[act(POINTS[i])] for i in range(6))


def group():
    even, odd = set(), set()
    for a in range(5):
        for b in range(5):
            for c in range(5):
                for d in range(5):
                    det = (a * d - b * c) % 5
                    if det:
                        (even if det in (1, 4) else odd).add(mobius(a, b, c, d))
    return sorted(even), sorted(odd)


A5, ODD = group()
assert len(A5) == 60 and len(ODD) == 60
ID = tuple(range(6))


def mul(g, h):                      # (g h)(i) = g(h(i))
    return tuple(g[h[i]] for i in range(6))


def inv(g):
    r = [0] * 6
    for i in range(6):
        r[g[i]] = i
    return tuple(r)


def oneline(s):
    return tuple(int(ch) for ch in s)


def fixcount(h):
    return sum(1 for i in range(6) if h[i] == i)


# coefficients c_h of the idempotent c = 1 - e_1 - e_W, in F_7
INV60 = pow(60, -1, P7)
C_COEF = {h: ((1 if h == ID else 0) - (1 + 5 * (fixcount(h) - 1)) * INV60) % P7 for h in A5}

# ---------------------------------------------------------------- linear algebra over F_7
# V has basis x_0..x_4 (indices 0..4) and y_0..y_4 (indices 5..9); w_i = e_i - e_5.


def w_image(g, i):
    """Coordinates of g(w_i) = w_{g(i)} - w_{g(5)} in the basis w_0..w_4 (w_5 = 0)."""
    v = [0] * 5
    if g[i] != 5:
        v[g[i]] += 1
    if g[5] != 5:
        v[g[5]] -= 1
    return [a % P7 for a in v]


def v_matrix(g, ybar):
    """Matrix on V of g on W_x plus ybar * g on W_y: column j is the image of basis vector j."""
    cols = []
    for j in range(10):
        img = w_image(g, j % 5)
        col = [0] * 10
        for i in range(5):
            if j < 5:
                col[i] = img[i]
            else:
                col[5 + i] = img[i] * ybar % P7
        cols.append(col)
    return cols


def wedge(a, b):
    """Product of two elements of the exterior algebra (dicts sorted-tuple -> coefficient)."""
    out = {}
    for ka, ca in a.items():
        for kb, cb in b.items():
            if set(ka) & set(kb):
                continue
            seq = list(ka + kb)
            sign = 1
            for i in range(len(seq)):                    # bubble sort, counting swaps
                for j in range(len(seq) - 1 - i):
                    if seq[j] > seq[j + 1]:
                        seq[j], seq[j + 1] = seq[j + 1], seq[j]
                        sign = -sign
            key = tuple(seq)
            out[key] = (out.get(key, 0) + sign * ca * cb) % P7
    return {k: c for k, c in out.items() if c}


def vec(cols, j):
    return {(i,): c for i, c in enumerate(cols[j]) if c}


def wedge2_apply(cols, elem):
    """Apply the second exterior power of the matrix to an element of the second power."""
    out = {}
    for (a, b), c in elem.items():
        for k, cc in wedge(vec(cols, a), vec(cols, b)).items():
            out[k] = (out.get(k, 0) + c * cc) % P7
    return {k: c for k, c in out.items() if c}


def add(acc, elem, scale):
    for k, c in elem.items():
        acc[k] = (acc.get(k, 0) + scale * c) % P7


def omega(a, b):
    if a < 5 <= b:
        return (1 if a == b - 5 else 0) + 1
    if b < 5 <= a:
        return -((1 if b == a - 5 else 0) + 1)
    return 0


BASIS2 = list(combinations(range(10), 2))          # the 45 classes xi_alpha


def I0(p, q):
    a1, a2 = p
    a3, a4 = q
    return (omega(a1, a2) * omega(a3, a4) - omega(a1, a3) * omega(a2, a4)
            + omega(a1, a4) * omega(a2, a3)) % P7


def mat_inverse(m):
    n = len(m)
    a = [row[:] + [1 if i == j else 0 for j in range(n)] for i, row in enumerate(m)]
    for col in range(n):
        piv = next(r for r in range(col, n) if a[r][col])
        a[col], a[piv] = a[piv], a[col]
        f = pow(a[col][col], -1, P7)
        a[col] = [x * f % P7 for x in a[col]]
        for r in range(n):
            if r != col and a[r][col]:
                g = a[r][col]
                a[r] = [(x - g * y) % P7 for x, y in zip(a[r], a[col])]
    return [row[n:] for row in a]


def rank(rows):
    rows = [r[:] for r in rows]
    rk, ncol = 0, len(rows[0]) if rows else 0
    for col in range(ncol):
        piv = next((r for r in range(rk, len(rows)) if rows[r][col]), None)
        if piv is None:
            continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        f = pow(rows[rk][col], -1, P7)
        rows[rk] = [x * f % P7 for x in rows[rk]]
        for r in range(len(rows)):
            if r != rk and rows[r][col]:
                g = rows[r][col]
                rows[r] = [(x - g * y) % P7 for x, y in zip(rows[r], rows[rk])]
        rk += 1
    return rk


G0 = [[I0(p, q) for q in BASIS2] for p in BASIS2]
assert rank(G0) == 45
G0INV = mat_inverse(G0)

# c acting on the second exterior power of V (g acting on both W_x and W_y)
C_ON_XI = []
for xi in BASIS2:
    acc = {}
    for h in A5:
        if C_COEF[h]:
            add(acc, wedge2_apply(v_matrix(h, 1), {xi: 1}), C_COEF[h])
    C_ON_XI.append(acc)

# ---------------------------------------------------------------- the space L
QUINT = [(I, tuple(j for j in range(5) if j not in I)) for I in combinations(range(5), 3)]
MONO = [I + tuple(5 + j for j in J)
        for I in combinations(range(5), 3) for J in combinations(range(5), 2)]
assert len(MONO) == 100


def det5(elem):
    return elem.get((0, 1, 2, 3, 4), 0)


def class_of(h, grp):
    return {mul(mul(k, h), inv(k)) for k in grp}


SHIFT = mobius(1, 1, 0, 1)                        # z -> z + 1, of order five, in A_5
CLASS5 = sorted(class_of(SHIFT, A5))
assert len(CLASS5) == 12
# C on the second exterior power of W (indices 0..4)
W2 = list(combinations(range(5), 2))


def c_on_w2(elem):
    acc = {}
    for h in CLASS5:
        add(acc, wedge2_apply(v_matrix(h, 1), elem), 1)
    return acc


def ell_basis():
    """Values of l_0, l_1, l_2 on the 100 monomials x_I ^ y_J."""
    basis = []
    for k in range(3):
        vals = {}
        for mono in MONO:
            I, J = mono[:3], tuple(j - 5 for j in mono[3:])
            b = {J: 1}
            for _ in range(k):
                b = c_on_w2(b)
            a = {I: 1}
            vals[mono] = det5(wedge(a, b)) % P7
        basis.append(vals)
    return basis


ELL = ell_basis()


def invariant(vals):
    for h in A5:
        m = v_matrix(h, 1)
        for mono in MONO:
            img = {(): 1}
            for j in mono:
                img = wedge(img, vec(m, j))
            if sum(c * vals.get(k, 0) for k, c in img.items()) % P7 != vals[mono]:
                return False
    return True


assert all(invariant(e) for e in ELL)
assert rank([[e[m] for m in MONO] for e in ELL]) == 3


def on_basis(elem5):
    """The values of l_0, l_1, l_2 on an element of the fifth exterior power of V."""
    return [sum(c * e.get(k, 0) for k, c in elem5.items()) % P7 for e in ELL]


def sgn_perm(seq):
    s, seq = 1, list(seq)
    for i in range(len(seq)):
        for j in range(len(seq) - 1 - i):
            if seq[j] > seq[j + 1]:
                seq[j], seq[j + 1] = seq[j + 1], seq[j]
                s = -s
    return s


D_ELEM = {}
for I, J in QUINT:
    D_ELEM[I + tuple(5 + j for j in J)] = sgn_perm(I + J) % P7
D_ROW = on_basis(D_ELEM)


def m_rows(p, gs, g_inverse=True, ybar=None):
    """m_{g,i} on the basis l_0, l_1, l_2 for g in gs and 0 <= i <= 4.

    The convention of the appendix is tau_g = g^-1 on W_x plus p g^-1 on W_y; g_inverse=False
    uses g in place of g^-1, and ybar replaces the scalar p mod 7."""
    rows = {}
    ybar = p % P7 if ybar is None else ybar
    for g in gs:
        tau = v_matrix(inv(g) if g_inverse else g, ybar)
        eta = [wedge2_apply(tau, C_ON_XI[b]) for b in range(45)]
        zeta = []
        for a in range(45):
            acc = {}
            for b in range(45):
                if G0INV[a][b]:
                    add(acc, eta[b], G0INV[a][b])
            zeta.append(acc)
        for i in range(5):
            total = {}
            for a, xi in enumerate(BASIS2):
                add(total, wedge(wedge({(i,): 1}, {xi: 1}), zeta[a]), 1)
            rows[(g, i)] = on_basis(total)
    return rows


# ---------------------------------------------------------------- tables and b_{g,i}
def extend(reps, grp):
    """chi(sigma_{h,i}) for every h in grp from the representatives, by
    sigma_{k h k^-1, i} = sigma_{h, k^-1 i} - sigma_{h, k^-1 5}, k in A_5; checks well-definedness."""
    full = {}
    for r, row in reps.items():
        r5 = list(row) + [0]
        for k in A5:
            h = mul(mul(k, r), inv(k))
            ki = inv(k)
            val = tuple((r5[ki[i]] - r5[ki[5]]) % P7 for i in range(5))
            if full.setdefault(h, val) != val:
                raise SystemExit("table not compatible with conjugation")
    assert set(full) == set(grp)
    return full


def b_values(full, gs, right=True):
    """b_{g,i} = sum_h c_h chi(sigma_{hg,i}); right=False uses gh in place of hg."""
    return {(g, i): sum(C_COEF[h] * full[mul(h, g) if right else mul(g, h)][i]
                        for h in A5) % P7
            for g in gs for i in range(5)}


def solve(rows, b):
    """Solutions l = (a_0, a_1, a_2) of rows . a = b: a particular one and a kernel basis."""
    keys = sorted(rows)
    aug = [rows[k] + [b[k]] for k in keys]
    r = 0
    pivots = []
    for col in range(3):
        piv = next((i for i in range(r, len(aug)) if aug[i][col]), None)
        if piv is None:
            continue
        aug[r], aug[piv] = aug[piv], aug[r]
        f = pow(aug[r][col], -1, P7)
        aug[r] = [x * f % P7 for x in aug[r]]
        for i in range(len(aug)):
            if i != r and aug[i][col]:
                g = aug[i][col]
                aug[i] = [(x - g * y) % P7 for x, y in zip(aug[i], aug[r])]
        pivots.append(col)
        r += 1
    if any(row[3] for row in aug[r:]):
        return None, None
    part = [0, 0, 0]
    for i, col in enumerate(pivots):
        part[col] = aug[i][3]
    free = [c for c in range(3) if c not in pivots]
    kernel = []
    for fcol in free:
        kv = [0, 0, 0]
        kv[fcol] = 1
        for i, col in enumerate(pivots):
            kv[col] = -aug[i][fcol] % P7
        kernel.append(kv)
    return part, kernel


def small_v(rows, order):
    """A vector v supported on the first rows (in the given order) spanning a space containing D."""
    chosen = []
    for k in order:
        if rank([rows[c] for c in chosen] + [rows[k]]) > len(chosen):
            chosen.append(k)
        if rank([rows[c] for c in chosen] + [D_ROW]) == len(chosen):
            break
    # solve sum_j v_j rows[chosen_j] = D_ROW (3 equations, len(chosen) unknowns)
    n = len(chosen)
    aug = [[rows[chosen[j]][e] for j in range(n)] + [D_ROW[e]] for e in range(3)]
    r, piv = 0, []
    for col in range(n):
        p = next((i for i in range(r, 3) if aug[i][col]), None)
        if p is None:
            continue
        aug[r], aug[p] = aug[p], aug[r]
        f = pow(aug[r][col], -1, P7)
        aug[r] = [x * f % P7 for x in aug[r]]
        for i in range(3):
            if i != r and aug[i][col]:
                g = aug[i][col]
                aug[i] = [(x - g * y) % P7 for x, y in zip(aug[i], aug[r])]
        piv.append(col)
        r += 1
    assert len(piv) == n and not any(aug[i][n] for i in range(r, 3))
    v = [aug[i][n] for i in range(n)]
    check = [sum(v[j] * rows[chosen[j]][e] for j in range(n)) % P7 for e in range(3)]
    assert check == D_ROW
    return list(zip(chosen, v))


def name(g):
    return "".join(str(x) for x in g)


def certificate(p, reps, grp, gs):
    full = extend(reps, grp)
    rows = m_rows(p, gs)
    b = b_values(full, gs)
    part, kernel = solve(rows, b)
    assert part is not None, "system not solvable"
    order = sorted(rows, key=lambda k: (k[0] != ID and k[0] not in reps, name(k[0]), k[1]))
    support = small_v(rows, order)
    n_value = sum(v * b[k] for k, v in support) % P7
    # N does not depend on the solution or on v
    assert sum(D_ROW[e] * part[e] for e in range(3)) % P7 == n_value
    for kv in kernel:
        assert sum(D_ROW[e] * kv[e] for e in range(3)) % P7 == 0
    return {
        "m_rank": rank([rows[k] for k in sorted(rows)]),
        "solution_l": part,
        "kernel": kernel,
        "v": [{"g": name(k[0]), "i": k[1], "v": v, "m_on_basis": rows[k], "b": b[k]}
              for k, v in support],
        "N": n_value,
    }, full, b


def variants(p, reps, grp, gs):
    """N under each combination of the conventions g or g^-1 in tau_g, p or p^-1 as the
    scalar on W_y, and hg or gh in b_{g,i}; "unsolvable" when the 300 equations have no
    solution.  Reversing the sign of D multiplies N by -1 and is not listed."""
    full = extend(reps, grp)
    out = {}
    for g_inverse in (True, False):
        for scalar in ("p", "p^-1"):
            ybar = p % P7 if scalar == "p" else pow(p, -1, P7)
            rows = m_rows(p, gs, g_inverse, ybar)
            for right in (True, False):
                b = b_values(full, gs, right)
                part, kernel = solve(rows, b)
                key = "tau:%s scalar:%s b:%s" % ("g^-1" if g_inverse else "g", scalar,
                                                 "hg" if right else "gh")
                if part is None:
                    out[key] = "unsolvable"
                    continue
                for kv in kernel:
                    assert sum(D_ROW[e] * kv[e] for e in range(3)) % P7 == 0
                out[key] = sum(D_ROW[e] * part[e] for e in range(3)) % P7
    return out


def swap_check(full_plus, full_minus):
    """Signs eps for which the table at s = 3 is eps times the transform of the table at -3."""
    result = {}
    for eps in (1, -1):
        ok = True
        for gamma in ODD:
            gi = inv(gamma)
            for h in A5:
                hp = mul(mul(gi, h), gamma)
                row = list(full_minus[hp]) + [0]
                pred = tuple(eps * (row[gi[i]] - row[gi[5]]) % P7 for i in range(5))
                if pred != full_plus[h]:
                    ok = False
        result[str(eps)] = ok
    return result


def main():
    src = json.loads(Path(sys.argv[1]).read_text())
    st = src["setting"]
    p, ell = st["p"], st["ell"]
    assert ell == P7, "CERT_ELL differs from the certificate's l"
    names = {"1": ID, "h2": "013254", "h5": "024153", "h5p": "045231", "h3": "120534"}
    reps = {k: (v if v == ID else oneline(v)) for k, v in names.items()}
    assert len({frozenset(class_of(h, A5)) for h in reps.values()}) == 5
    marks = sorted(src["markings"], key=lambda k: int(k[2:]))
    tables, fulls, out = {}, {}, {"p": p, "ell": ell, "w": st["w"], "D_on_basis": D_ROW,
                                  "rank_basis": 3}
    agree = True
    for key in marks:
        cls = src["markings"][key]["classes"]
        tables[key] = {reps[n]: tuple(cls[n]["log_sigma"]) for n in names}
        res, fulls[key], _ = certificate(p, tables[key], A5, A5)
        out[key] = {"N": res["N"], "m_rank": res["m_rank"], "solution_l": res["solution_l"],
                    "kernel": res["kernel"], "v": res["v"],
                    "conventions": variants(p, tables[key], A5, A5)}
        agree &= res["N"] == src["markings"][key]["N"]
    a, b = marks
    out["swap"] = swap_check(fulls[a], fulls[b])
    out["N_agrees_with_cert"] = agree
    json.dump(out, sys.stdout, indent=1, sort_keys=True)
    sys.stdout.write("\n")
    sys.exit(0 if agree and sorted(out["swap"].values()) == [False, True] else 1)


if __name__ == "__main__":
    main()
