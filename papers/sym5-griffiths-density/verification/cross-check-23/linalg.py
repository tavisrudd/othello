"""Second implementation of the linear algebra over F_7 in the certificate at 23.

Run with no argument to print the result (canonical JSON) to stdout, or with
--check to compare a fresh computation with linalg.json byte for byte.
Standard-library Python, exact arithmetic modulo 7 and modulo 23 only.

Written from the formulas of the manuscript (Appendix C, "Cohomology of the
Fano surface modulo seven" to "The finite computation and the proof"); it
shares no code with detector-23/ or fixed-lines-23/.  It recomputes

  (a) Proposition cert-computation(1), the cubic part: Phi_s over F_23 at
      s = 3, -3 from the formula Phi_s(v) = -P(a,b) - (3a - theta b) v/theta^2
      with a = (-3v - theta - 3)/mu, b = ((theta+3)v + theta)/mu, its
      discriminant, and that its constant term is minus its leading
      coefficient;
  (b) Proposition cert-computation(2): rank 45 of I_0, dim L = 3, the forms
      m_{g,i} span a plane in the dual of L, and D lies in it;
  (c) Proposition cert-computation(4): the 300 equations m_{g,i}(l) = b_{g,i}
      are solvable and N_s = D(l) = 5, taking the vectors of part (3) of that
      proposition as input;
  (d) controls: the same system after deliberate errors in the input or in
      the conventions.  Each is recorded with whether the system is still
      solvable and, if so, the value N_s.  Solvability is a consistency check
      only; the record shows which errors it detects;
  (e) for each class representative h, the vectors for which the extension
      of sigma below is well defined (r1,r1,r2,r2,0), (r3,0,0,0,0),
      (r4,0,0,0,0), (r5,r5,r5,0,0) for h2, h5, h5p, h3, and the linear
      relations among r1..r5 equivalent to solvability of the 300 equations.

Conventions.  Labels 0..5 are the points (inf, 0, 1, 4, 2, 3) of P^1(F_5);
A_5 = PSL_2(F_5) acts on them by Moebius maps; products are composition,
(gh)(i) = g(h(i)).  V has basis x_0..x_4, y_0..y_4 (indices 0..9), each
x_i and y_i corresponding to e_i - e_5, so g acts by
x_i -> x_{g(i)} - x_{g(5)} with x_5 = 0, and likewise on y.  The form omega
has omega(x_i, y_j) = delta_ij + 1.  c_h = [h = 1] - (1 + 5(#Fix(h) - 1))/60,
tau_g = wedge^2(g^{-1} on W_x  +  2 g^{-1} on W_y), L is the space of
A_5-invariant forms on wedge^3 W_x (x) wedge^2 W_y (computed here as the
image of the Reynolds operator), and
  m_{g,i}(l) = sum_{alpha,beta} (I_0^{-1})_{alpha beta} l(x_i ^ xi_alpha ^ tau_g(c xi_beta)),
  D(l) = sum_{I,J} sgn(I,J) l(x_I ^ y_J),
  b_{g,i} = sum_h c_h chi(sigma_{hg,i}),
with sigma extended from the class representatives by
chi(sigma_{k h k^{-1}, i}) = chi(sigma_{h, k^{-1}(i)}) - chi(sigma_{h, k^{-1}(5)}),
chi(sigma_{h,5}) = 0; the extension is checked to be well defined.
"""
from itertools import combinations
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ELL = 7
P = 23
POINTS = [None, 0, 1, 4, 2, 3]  # None is the point at infinity

# Proposition cert-computation(3): the vectors (chi(sigma_{h,i}))_{0<=i<=4}.
REPS = {"h2": "013254", "h5": "024153", "h5p": "045231", "h3": "120534"}
VECTORS = {
    3: {"h2": (3, 3, 3, 3, 0), "h5": (5, 0, 0, 0, 0), "h5p": (5, 0, 0, 0, 0), "h3": (6, 6, 6, 0, 0)},
    -3: {"h2": (0, 0, 3, 3, 0), "h5": (2, 0, 0, 0, 0), "h5p": (2, 0, 0, 0, 0), "h3": (6, 6, 6, 0, 0)},
}


def need(ok, message):
    if not ok:
        raise SystemExit("linalg.py: " + message)


# ---------------------------------------------------------------- the group
def moebius(a, b, c, d, z):
    if z is None:
        return None if c % 5 == 0 else a * pow(c, -1, 5) % 5
    den = (c * z + d) % 5
    if den == 0:
        return None
    return (a * z + b) * pow(den, -1, 5) % 5


def build_a5():
    perms = set()
    for a in range(5):
        for b in range(5):
            for c in range(5):
                for d in range(5):
                    if (a * d - b * c) % 5 in (1, 4):  # squares: PSL_2(F_5)
                        perms.add(tuple(POINTS.index(moebius(a, b, c, d, z)) for z in POINTS))
    need(len(perms) == 60, "PSL_2(F_5) does not have 60 elements")
    return sorted(perms)


def compose(g, h):
    return tuple(g[h[i]] for i in range(6))


def inverse(g):
    out = [0] * 6
    for i, gi in enumerate(g):
        out[gi] = i
    return tuple(out)


IDENTITY = tuple(range(6))


# ------------------------------------------------------- linear algebra mod 7
def row_reduce(rows, ncols, mod=ELL):
    """Reduced row echelon form; returns (rows, pivot columns)."""
    rows = [[v % mod for v in r] for r in rows]
    pivots = []
    r = 0
    for c in range(ncols):
        k = next((i for i in range(r, len(rows)) if rows[i][c]), None)
        if k is None:
            continue
        rows[r], rows[k] = rows[k], rows[r]
        inv = pow(rows[r][c], -1, mod)
        rows[r] = [v * inv % mod for v in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c]:
                f = rows[i][c]
                rows[i] = [(v - f * w) % mod for v, w in zip(rows[i], rows[r])]
        pivots.append(c)
        r += 1
    return rows[:r], pivots


def rank(rows, ncols):
    return len(row_reduce(rows, ncols)[1])


def mat_inverse(m):
    n = len(m)
    rows, pivots = row_reduce([m[i] + [int(i == j) for j in range(n)] for i in range(n)], 2 * n)
    need(pivots[:n] == list(range(n)), "matrix is singular")
    return [r[n:] for r in rows]


# ------------------------------------------------------------ exterior algebra
def wedge_sign(a, b):
    """Sign of e_A ^ e_B as a multiple of e_{A u B} for disjoint bit masks A, B."""
    swaps = 0
    for j in range(10):
        if b >> j & 1:
            swaps += bin(a >> (j + 1)).count("1")
    return -1 if swaps % 2 else 1


def wedge(u, v):
    out = {}
    for a, ca in u.items():
        for b, cb in v.items():
            if a & b:
                continue
            k = a | b
            out[k] = (out.get(k, 0) + wedge_sign(a, b) * ca * cb) % ELL
    return {k: c for k, c in out.items() if c}


PAIRS = [(1 << i) | (1 << j) for i, j in combinations(range(10), 2)]  # basis xi_alpha of wedge^2
PAIR_INDEX = {m: n for n, m in enumerate(PAIRS)}


def action_matrix(g, scale_y=1):
    """Columns: images of the basis x_0..x_4, y_0..y_4 under g (x_5 = y_5 = 0)."""
    m = [[0] * 10 for _ in range(10)]
    for block, scale in ((0, 1), (5, scale_y)):
        for i in range(5):
            if g[i] != 5:
                m[block + g[i]][block + i] += scale
            if g[5] != 5:
                m[block + g[5]][block + i] -= scale
    return [[v % ELL for v in row] for row in m]


def wedge2(m):
    """Matrix of wedge^2 m on the basis PAIRS, as a list of column dictionaries."""
    cols = []
    for mask in PAIRS:
        a, b = [j for j in range(10) if mask >> j & 1]
        col = {}
        for c, d in combinations(range(10), 2):
            v = (m[c][a] * m[d][b] - m[d][a] * m[c][b]) % ELL
            if v:
                col[(1 << c) | (1 << d)] = v
        cols.append(col)
    return cols


def apply(cols, vec):
    out = {}
    for mask, c in vec.items():
        for k, v in cols[PAIR_INDEX[mask]].items():
            out[k] = (out.get(k, 0) + c * v) % ELL
    return {k: v for k, v in out.items() if v}


def omega(a, b):
    if a < 5 <= b:
        return int(a == b - 5) + 1
    if b < 5 <= a:
        return -(int(b == a - 5) + 1)
    return 0


def i0(p, q):
    a1, a2 = [j for j in range(10) if p >> j & 1]
    a3, a4 = [j for j in range(10) if q >> j & 1]
    return (omega(a1, a2) * omega(a3, a4) - omega(a1, a3) * omega(a2, a4)
            + omega(a1, a4) * omega(a2, a3)) % ELL


# The summand wedge^3 W_x (x) wedge^2 W_y of wedge^5 V.
MIXED = [sum(1 << i for i in I) | sum(1 << (5 + j) for j in J)
         for I in combinations(range(5), 3) for J in combinations(range(5), 2)]
MIXED_INDEX = {m: n for n, m in enumerate(MIXED)}


def minor(m, rows, cols):
    """Determinant mod 7 of a square submatrix (size at most three)."""
    if len(rows) == 1:
        return m[rows[0]][cols[0]]
    total = 0
    for k, c in enumerate(cols):
        rest = cols[:k] + cols[k + 1:]
        total += (-1) ** k * m[rows[0]][c] * minor(m, rows[1:], rest)
    return total % ELL


_MIXED_CACHE = {}


def mixed_action(g):
    """Matrix of wedge^5 g on MIXED (rows: image coordinates)."""
    if g in _MIXED_CACHE:
        return _MIXED_CACHE[g]
    m = action_matrix(g)
    out = [[0] * 100 for _ in range(100)]
    for col, src in enumerate(MIXED):
        si = [j for j in range(5) if src >> j & 1]
        sj = [j for j in range(5, 10) if src >> j & 1]
        for row, dst in enumerate(MIXED):
            di = [j for j in range(5) if dst >> j & 1]
            dj = [j for j in range(5, 10) if dst >> j & 1]
            out[row][col] = minor(m, di, si) * minor(m, dj, sj) % ELL
    _MIXED_CACHE[g] = out
    return out


def sign_of(sequence):
    sign = 1
    for i in range(len(sequence)):
        for j in range(i + 1, len(sequence)):
            if sequence[i] > sequence[j]:
                sign = -sign
    return sign


# ---------------------------------------------------------------- the forms
def invariant_forms(group):
    """Basis of L: the row space of the Reynolds operator (1/60) sum_g rho(g)."""
    total = [[0] * 100 for _ in range(100)]
    for g in group:
        m = mixed_action(g)
        for r in range(100):
            for c in range(100):
                total[r][c] += m[r][c]
    inv60 = pow(60, -1, ELL)
    # A form l (row vector) is invariant iff l = l R; its rows span L.
    reynolds = [[total[r][c] * inv60 % ELL for c in range(100)] for r in range(100)]
    basis, _ = row_reduce(reynolds, 100)
    for row in basis:  # each basis form is invariant
        for g in group:
            m = mixed_action(g)
            need(all(sum(row[r] * m[r][c] for r in range(100)) % ELL == row[c] for c in range(100)),
                 "Reynolds image not invariant")
    return basis


def evaluate(forms, vec):
    return [sum(f[MIXED_INDEX[k]] * c for k, c in vec.items() if k in MIXED_INDEX) % ELL for f in forms]


def central_c(group):
    inv60 = pow(60, -1, ELL)
    return {h: (int(h == IDENTITY) - (1 + 5 * (sum(h[i] == i for i in range(6)) - 1)) * inv60) % ELL
            for h in group}


def m_forms(group, forms, coeff, i0inv, invert_g=True, scale=2):
    c2 = [dict() for _ in PAIRS]
    for h, ch in coeff.items():
        if not ch:
            continue
        cols = wedge2(action_matrix(h))
        for n in range(45):
            for k, v in cols[n].items():
                c2[n][k] = (c2[n].get(k, 0) + ch * v) % ELL
    result = {}
    for g in group:
        tau = wedge2(action_matrix(inverse(g) if invert_g else g, scale_y=scale))
        images = [apply(tau, c2[b]) for b in range(45)]  # tau_g(c xi_beta)
        etas = []
        for a in range(45):
            eta = {}
            for b in range(45):
                if i0inv[a][b]:
                    for k, v in images[b].items():
                        eta[k] = (eta.get(k, 0) + i0inv[a][b] * v) % ELL
            etas.append(eta)
        for i in range(5):
            total = {}
            for a in range(45):
                for k, v in wedge(wedge({1 << i: 1}, {PAIRS[a]: 1}), etas[a]).items():
                    total[k] = (total.get(k, 0) + v) % ELL
            result[(g, i)] = evaluate(forms, total)
    return result


def d_form(forms):
    vec = {}
    for I in combinations(range(5), 3):
        J = tuple(j for j in range(5) if j not in I)
        mask = sum(1 << i for i in I) | sum(1 << (5 + j) for j in J)
        vec[mask] = sign_of(I + J) % ELL
    return evaluate(forms, vec)


def sigma_table(group, vectors):
    """chi(sigma_{h,i}) for every h in A_5 from the class representatives."""
    table = {IDENTITY: (0,) * 6}
    for name, word in REPS.items():
        h = tuple(int(ch) for ch in word)
        need(h in group, name + " is not in A_5")
        base = tuple(vectors[name]) + (0,)
        for k in group:
            kinv = inverse(k)
            conj = compose(compose(k, h), kinv)
            value = tuple((base[kinv[i]] - base[kinv[5]]) % ELL for i in range(5)) + (0,)
            if table.get(conj, value) != value:
                return None
            table[conj] = value
    need(len(table) == 60, "class representatives do not cover A_5")
    return table


def solve(group, coeff, mvals, dvec, vectors, right_product=False):
    sig = sigma_table(group, vectors)
    if sig is None:
        return {"sigma_extension_well_defined": False}
    keys = sorted(mvals)
    rhs = {}
    for g, i in keys:
        rhs[(g, i)] = sum(ch * sig[compose(g, h) if right_product else compose(h, g)][i]
                          for h, ch in coeff.items()) % ELL
    nforms = len(dvec)
    augmented = [list(mvals[k]) + [rhs[k]] for k in keys]
    rows, pivots = row_reduce(augmented, nforms + 1)
    if nforms in pivots:
        return {"sigma_extension_well_defined": True, "solvable": False}
    solution = [0] * nforms
    for row, c in zip(rows, pivots):
        solution[c] = row[nforms]
    return {"sigma_extension_well_defined": True, "solvable": True,
            "N": sum(s * d for s, d in zip(solution, dvec)) % ELL}


def nullspace(rows, ncols):
    reduced, pivots = row_reduce(rows, ncols)
    basis = []
    for free in (c for c in range(ncols) if c not in pivots):
        vec = [0] * ncols
        vec[free] = 1
        for row, c in zip(reduced, pivots):
            vec[c] = -row[free] % ELL
        basis.append(vec)
    return basis


def admissible_shapes(group):
    """For each representative h, the vectors for which the extension of sigma is well defined."""
    shapes = {}
    for name, word in REPS.items():
        h = tuple(int(ch) for ch in word)
        rows = []
        for k in group:
            if compose(compose(k, h), inverse(k)) != h:
                continue
            kinv = inverse(k)
            for i in range(5):
                row = [0] * 6
                row[i] += 1
                row[kinv[i]] -= 1
                row[kinv[5]] += 1
                rows.append([row[j] % ELL for j in range(5)])  # coordinate 5 is zero
        shapes[name] = nullspace(rows, 5)
    return shapes


PARAMETER_SHAPES = {  # (r1, ..., r5) -> the vectors of Proposition cert-computation(3)
    "h2": lambda r: (r[0], r[0], r[1], r[1], 0), "h5": lambda r: (r[2], 0, 0, 0, 0),
    "h5p": lambda r: (r[3], 0, 0, 0, 0), "h3": lambda r: (r[4], r[4], r[4], 0, 0)}


def solvability_relations(group, coeff, mvals):
    """Linear relations among (r1, ..., r5) equivalent to solvability of the 300 equations."""
    keys = sorted(mvals)
    nforms = len(mvals[keys[0]])
    columns = []
    for k in range(5):
        unit = [int(j == k) for j in range(5)]
        sig = sigma_table(group, {name: f(unit) for name, f in PARAMETER_SHAPES.items()})
        need(sig is not None, "parameter shape not admissible")
        columns.append([sum(ch * sig[compose(h, g)][i] for h, ch in coeff.items()) % ELL
                        for g, i in keys])
    rows = [list(mvals[key]) + [columns[k][n] for k in range(5)] for n, key in enumerate(keys)]
    solvable = [vec[nforms:] for vec in nullspace(rows, nforms + 5)]
    relations = nullspace(solvable, 5) if solvable else [[int(i == j) for j in range(5)] for i in range(5)]
    normalized = []
    for rel in relations:
        lead = next(v for v in rel if v)
        normalized.append([v * pow(lead, -1, ELL) % ELL for v in rel])
    return {"dimension_of_solvable_parameters": rank(solvable, 5), "relations": normalized}


# --------------------------------------------------------- the cubic Phi_s
def poly_mul(a, b, mod=P):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] = (out[i + j] + x * y) % mod
    return out


def poly_add(*polys, mod=P):
    out = [0] * max(len(p) for p in polys)
    for p in polys:
        for i, x in enumerate(p):
            out[i] = (out[i] + x) % mod
    return out


def poly_scale(a, c, mod=P):
    return [x * c % mod for x in a]


def phi(s):
    theta = 6 * pow((s - 1) % P, -1, P) % P
    mu = (theta * theta + 3 * theta + 9) % P
    imu = pow(mu, -1, P)
    a = [(-theta - 3) * imu % P, -3 * imu % P]           # coefficients in v, low to high
    b = [theta * imu % P, (theta + 3) * imu % P]
    a2, b2 = poly_mul(a, a), poly_mul(b, b)
    cubic = poly_add(poly_mul(a2, a), poly_mul(a2, b), poly_scale(poly_mul(a, b2), -2),
                     poly_scale(poly_mul(b2, b), -1))
    pab = poly_add(poly_scale(cubic, theta), poly_scale(poly_mul(poly_mul(a, b), poly_add(a, b)), -3))
    lin = poly_mul(poly_add(poly_scale(a, 3), poly_scale(b, -theta)), [0, pow(theta * theta, -1, P)])
    coeffs = poly_add(poly_scale(pab, -1), poly_scale(lin, -1))
    need(len(coeffs) == 4, "Phi_s is not a cubic")
    d0, g1, b2_, a3 = coeffs
    disc = (b2_ ** 2 * g1 ** 2 - 4 * a3 * g1 ** 3 - 4 * b2_ ** 3 * d0 - 27 * a3 ** 2 * d0 ** 2
            + 18 * a3 * b2_ * g1 * d0) % P
    return {"theta": theta, "mu": mu, "coefficients_high_to_low": [a3, b2_, g1, d0],
            "discriminant": disc, "constant_term_is_minus_leading": (d0 + a3) % P == 0}


# ------------------------------------------------------------------ driver
def certificate():
    group = build_a5()
    orbit = sorted({tuple(sorted(g[i] for i in (0, 1, 2))) for g in group})
    coeff = central_c(group)
    need(all(coeff[h] == coeff[inverse(h)] for h in group), "c_h != c_{h^-1}")
    gram = [[i0(p, q) for q in PAIRS] for p in PAIRS]
    i0_rank = rank(gram, 45)
    i0inv = mat_inverse(gram)
    forms = invariant_forms(group)
    mvals = m_forms(group, forms, coeff, i0inv)
    dvec = d_form(forms)
    mrows = [mvals[k] for k in sorted(mvals)]
    m_rank = rank(mrows, len(forms))
    d_in_span = rank(mrows + [dvec], len(forms)) == m_rank
    out = {
        "A5_order": len(group),
        "orbit_O": [list(t) for t in orbit],
        "I0_rank": i0_rank,
        "dim_L": len(forms),
        "m_rank": m_rank,
        "D_in_span_of_m": d_in_span,
        "D_nonzero_on_L": any(dvec),
        "markings": {},
        "sigma_vectors_admissible_shapes": admissible_shapes(group),
        "solvability_on_admissible_vectors": solvability_relations(group, coeff, mvals),
    }
    for s in (3, -3):
        record = {"Phi_s_mod_23": phi(s), "system": solve(group, coeff, mvals, dvec, VECTORS[s])}
        controls = {}
        # Errors in the conventions.
        variants = {
            "tau_g_with_g_for_g_inverse": m_forms(group, forms, coeff, i0inv, invert_g=False),
            "tau_g_with_scalar_4_for_2": m_forms(group, forms, coeff, i0inv, scale=4),
        }
        for name, mv in variants.items():
            controls[name] = solve(group, coeff, mv, dvec, VECTORS[s])
        controls["b_with_gh_for_hg"] = solve(group, coeff, mvals, dvec, VECTORS[s], right_product=True)
        # Errors in the input vectors: a zeroed vector, and every single-entry change.
        for name in REPS:
            zeroed = dict(VECTORS[s])
            zeroed[name] = (0, 0, 0, 0, 0)
            controls[name + "_zeroed"] = solve(group, coeff, mvals, dvec, zeroed)
        single = {}
        for name in REPS:
            by_extension = by_solvability = undetected = 0
            values = set()
            for i in range(5):
                for delta in range(1, ELL):
                    changed = dict(VECTORS[s])
                    vec = list(changed[name])
                    vec[i] = (vec[i] + delta) % ELL
                    changed[name] = tuple(vec)
                    res = solve(group, coeff, mvals, dvec, changed)
                    if not res["sigma_extension_well_defined"]:
                        by_extension += 1
                    elif not res["solvable"]:
                        by_solvability += 1
                    else:
                        undetected += 1
                        values.add(res["N"])
            single[name] = {"changes": 5 * (ELL - 1), "detected_by_extension": by_extension,
                            "detected_by_solvability": by_solvability, "undetected": undetected,
                            "N_when_undetected": sorted(values)}
        controls["single_entry_changes"] = single
        record["controls"] = controls
        out["markings"]["s=%d" % s] = record
    need(out["I0_rank"] == 45 and out["dim_L"] == 3 and out["m_rank"] == 2 and out["D_in_span_of_m"],
         "Proposition cert-computation(2) not reproduced")
    for s, coeffs, disc in ((3, [21, 6, 12, 2], 3), (-3, [8, 2, 1, 15], 9)):
        rec = out["markings"]["s=%d" % s]
        need(rec["Phi_s_mod_23"]["coefficients_high_to_low"] == coeffs
             and rec["Phi_s_mod_23"]["discriminant"] == disc
             and rec["Phi_s_mod_23"]["constant_term_is_minus_leading"], "Phi_s not reproduced")
        need(rec["system"] == {"sigma_extension_well_defined": True, "solvable": True, "N": 5},
             "N_s = 5 not reproduced")
    return out


def main():
    text = json.dumps(certificate(), indent=1, sort_keys=True) + "\n"
    if sys.argv[1:] == ["--check"]:
        if text != (HERE / "linalg.json").read_text():
            raise SystemExit("linalg.json differs")
        print("Second implementation of the linear algebra at 23 verified")
    else:
        sys.stdout.write(text)


if __name__ == "__main__":
    main()
