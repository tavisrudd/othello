#!/usr/bin/env python3
"""C1422 link check 4: Hermitian order-six conference matrices (conference-cut-spectra) versus
the icosahedral pencil s + t c.

Part A (exact, sympy): for a 3x3 zero-diagonal Hermitian block A with unimodular entries,
  det(I + A/sqrt5) = 2/5 + 2 Re(A01 A12 A20)/(5 sqrt5),
so by Cauchy-Binet, for the rank-3 projector P_+ = (I + C/sqrt5)/2 of any Hermitian conference
matrix C of order six and X_+(x) = compression of diag(x) to W_+,
  det X_+(x) = sum_T x_T det P_+[T,T] = (e3(x) + c_C(x)/sqrt5)/20,  c_C = sum_T r_T x_T,
and on sum x = 0 (s = 3 e3): 300 det X_+ = 5 s + 3 sqrt5 c_C.
Part B (numerical, numpy/scipy; exploration only): random Hermitian conference matrices found by
least squares; checks the Cauchy-Binet formula, r_{T^c} = -r_T (complementary minors of a
projector), and whether c_C is ever in span(s, c_S') for a Paley pattern, i.e. |r_T| constant.

Replay: taskset -c 0-2,4-14,16-23 uv run --no-project --with sympy --with numpy --with scipy \
        python -I hermitian_holonomy.py
"""
import itertools
import json
import numpy as np
import sympy as sp
from scipy.optimize import least_squares

out = {"schema": "c1422-hermitian-holonomy-v1"}

# ---- Part A: exact block identity.
a, b, c = sp.symbols("a b c", real=True)
p, q, r = sp.exp(sp.I * a), sp.exp(sp.I * b), sp.exp(sp.I * c)
A = sp.Matrix([[0, p, sp.conjugate(q)], [sp.conjugate(p), 0, r], [q, sp.conjugate(r), 0]])
assert sp.simplify(A - A.H) == sp.zeros(3, 3)
lhs = sp.simplify(sp.expand((sp.eye(3) + A / sp.sqrt(5)).det()))
hol = sp.re(sp.expand(p * r * q))   # A01 A12 A20 = p * r * q
rhs = sp.Rational(2, 5) + 2 * hol / (5 * sp.sqrt(5))
out["A_block_identity_exact"] = bool(sp.simplify(sp.expand_complex(lhs - rhs)) == 0)
# charpoly z^3 - 3z - 2 r_T (as in the paper's proof)
zz = sp.symbols("zz")
cp = sp.expand((zz * sp.eye(3) - A).det()).rewrite(sp.cos)
out["A_charpoly_exact"] = bool(sp.simplify(sp.expand(cp - (zz ** 3 - 3 * zz - 2 * hol.rewrite(sp.cos)))) == 0)

# ---- Part B: numerical exploration.
rng = np.random.default_rng(20261209)
IU = [(i, j) for i in range(6) for j in range(i + 1, 6)]
TR = list(itertools.combinations(range(6), 3))
COMP = {T: tuple(sorted(set(range(6)) - set(T))) for T in TR}


def build(th):
    C = np.zeros((6, 6), complex)
    for k, (i, j) in enumerate(IU):
        C[i, j] = np.exp(1j * th[k])
        C[j, i] = np.conj(C[i, j])
    return C


def resid(th):
    C = build(th)
    R = C @ C - 5 * np.eye(6)
    iu = np.triu_indices(6)
    return np.concatenate([R[iu].real, R[iu].imag])


def holonomies(C):
    return {T: float(np.real(C[T[0], T[1]] * C[T[1], T[2]] * C[T[2], T[0]])) for T in TR}


sols = []
for trial in range(400):
    th0 = rng.uniform(0, 2 * np.pi, 15)
    fit = least_squares(resid, th0, xtol=1e-15, ftol=1e-15, gtol=1e-15)
    if np.max(np.abs(resid(fit.x))) < 1e-11:
        sols.append(fit.x)
out["numerical_solutions_found"] = len(sols)

cb_err, comp_err, spreads, real_like, abs_r = 0.0, 0.0, [], 0, []
for th in sols:
    C = build(th)
    rT = holonomies(C)
    w, V = np.linalg.eigh(C)
    Qp = V[:, w > 0]
    for _ in range(3):
        x = rng.normal(size=6)
        x -= x.mean()
        det = np.linalg.det(Qp.conj().T @ np.diag(x) @ Qp).real
        s = np.sum(x ** 3)
        cC = sum(rT[T] * x[T[0]] * x[T[1]] * x[T[2]] for T in TR)
        cb_err = max(cb_err, abs(300 * det - (5 * s + 3 * np.sqrt(5) * cC)))
    comp_err = max(comp_err, max(abs(rT[T] + rT[COMP[T]]) for T in TR))
    vals = np.abs(np.array(list(rT.values())))
    spreads.append(float(vals.max() - vals.min()))
    abs_r.extend(vals.tolist())
    if vals.max() - vals.min() < 1e-8:
        real_like += 1
out["cauchy_binet_max_error"] = cb_err
out["complement_r_Tc_plus_r_T_max_error"] = comp_err
out["solutions_with_constant_abs_r_T"] = real_like
out["min_spread_of_abs_r_T_among_nonconstant"] = min([s for s in spreads if s > 1e-8], default=None)
out["abs_r_T_range"] = [min(abs_r), max(abs_r)] if abs_r else None
out["distinct_abs_r_T_per_solution_hist"] = {}
for th in sols:
    vals = sorted({round(abs(v), 8) for v in holonomies(build(th)).values()})
    k = str(len(vals))
    out["distinct_abs_r_T_per_solution_hist"][k] = out["distinct_abs_r_T_per_solution_hist"].get(k, 0) + 1
# Structure of the non-unit triangles: are they the 8 faces of an octahedron, i.e. the triples
# transversal to a perfect matching of the six points (one point from each of three pairs)?
MATCHINGS = []
for m in itertools.permutations(range(6)):
    pairs = tuple(sorted(tuple(sorted(m[2 * k:2 * k + 2])) for k in range(3)))
    if pairs not in MATCHINGS:
        MATCHINGS.append(pairs)
octa = {}
for M in MATCHINGS:
    octa[M] = {tuple(sorted(t)) for t in itertools.product(*M)}
oct_ok, n_nonunit = 0, {}
for th in sols:
    rT = holonomies(build(th))
    nonunit = {T for T in TR if abs(abs(rT[T]) - 1) > 1e-6}
    n_nonunit[str(len(nonunit))] = n_nonunit.get(str(len(nonunit)), 0) + 1
    if nonunit and any(nonunit == F for F in octa.values()):
        oct_ok += 1
out["nonunit_triangle_count_hist"] = n_nonunit
out["nonunit_triangles_are_octahedral_faces_of_a_matching"] = oct_ok
print(json.dumps(out, sort_keys=True, indent=1, default=str))
