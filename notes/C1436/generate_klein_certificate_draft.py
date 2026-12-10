#!/usr/bin/env python3
# DRAFT (notes only, not part of the Lean package): over-cap Klein certificate generator; see notes/C1436/index.org, batch-2 follow-up. Paths assume it sits in papers/icosahedral-cubic-pencil/lean/verification/.
"""Generate the certificate modules for the location of Klein's cubic in the pencil.

Construction (the manuscript's proof of the Klein theorem): the Weil
representation of PSL_2(F_11) on the odd functions on F_11 (basis
e_x = delta_x - delta_{-x}, x = 1..5) is given by T_u = diag(zeta^{5x^2}),
T_w = (zeta^{xy} - zeta^{-xy})_{y,x} and T_l = T_w T_u T_w^{-1}, zeta a primitive
eleventh root of unity.  The elements g = u l u and g' = u^2 l^6 generate an A_5.
The script

* checks g^2 = g'^3 = (g g')^5 = 1 and the traces 1, -1 (the character of H);
* finds the PSL_2(F_11)-invariant cubic (one-dimensional) and the A_5-invariant
  cubics (two-dimensional);
* chooses an involution s and an element t of order three in PSL_2(F_5), acting
  on the coordinates y of H, with s t of order five, and solves for the
  intertwiner P with P s = g P and P t = g' P (one-dimensional);
* pulls the Klein-invariant cubic back by P and writes it as kappa (s + t c).

All arithmetic is exact in Q(zeta_11).  The outputs are Lean modules under
`TavisRuddFiniteGeom/Papers/IcosahedralCubicPencil/`: `KleinMemberData.lean`
(definitions and the small identities), `KleinIntertwinerInverse.lean` (the inverse
of P), `KleinPullbackTerm{0..4}.lean` (the five monomial terms of the pulled-back
cubic, each reduced modulo the cyclotomic polynomial) and `KleinPullback.lean`
(the identity).  Lean re-checks every identity with `linear_combination`; nothing
generated here is trusted.

Usage (from the package root):

    uv run --no-project --with sympy==1.14.0 python -I \\
        verification/generate_klein_certificate.py --write | --check
"""

from __future__ import annotations

import functools
import itertools
import sys
from fractions import Fraction as Fr
from math import lcm
from pathlib import Path

import sympy as sp

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "TavisRuddFiniteGeom" / "Papers" / "IcosahedralCubicPencil"
NAMESPACE = "TavisRuddFiniteGeom.Papers.IcosahedralCubicPencil"

# ------------------------------------------------------------------ Q(zeta_11)
DEG = 10


def Zc(*c):
    c = list(c) + [0] * (DEG - len(c))
    return tuple(Fr(x) for x in c)


ZERO, ONE = Zc(0), Zc(1)


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def scal(k, a):
    return tuple(Fr(k) * x for x in a)


def mul(a, b):
    d = [Fr(0)] * 11
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    d[(i + j) % 11] += x * y
    return tuple(d[i] - d[10] for i in range(10))


def zp(k):
    d = [Fr(0)] * 11
    d[k % 11] = Fr(1)
    return tuple(d[i] - d[10] for i in range(10))


def iszero(a):
    return all(x == 0 for x in a)


def conj(a, k):
    r = ZERO
    for i, x in enumerate(a):
        if x:
            r = add(r, scal(x, zp(i * k)))
    return r


def inv(a):
    r = ONE
    for k in range(2, 11):
        r = mul(r, conj(a, k))
    n = mul(a, r)
    assert all(x == 0 for x in n[1:])
    return scal(Fr(1) / n[0], r)


def mm(A, B):
    return [[functools.reduce(add, [mul(A[i][k], B[k][j]) for k in range(len(B))], ZERO)
             for j in range(len(B[0]))] for i in range(len(A))]


def eye(n):
    return [[ONE if i == j else ZERO for j in range(n)] for i in range(n)]


def minv(A):
    n = len(A)
    M = [A[i][:] + eye(n)[i] for i in range(n)]
    for c in range(n):
        p = next(r for r in range(c, n) if not iszero(M[r][c]))
        M[c], M[p] = M[p], M[c]
        iv = inv(M[c][c])
        M[c] = [mul(iv, x) for x in M[c]]
        for r in range(n):
            if r != c and not iszero(M[r][c]):
                f = M[r][c]
                M[r] = [sub(x, mul(f, y)) for x, y in zip(M[r], M[c])]
    return [r[n:] for r in M]


def pw(A, k):
    R = eye(len(A))
    for _ in range(k):
        R = mm(R, A)
    return R


def is_identity(A):
    return all((iszero(sub(A[i][j], ONE)) if i == j else iszero(A[i][j]))
               for i in range(len(A)) for j in range(len(A)))


def trace(A):
    return functools.reduce(add, [A[i][i] for i in range(len(A))], ZERO)


def nullspace(R, n):
    R = [r[:] for r in R]
    piv, r0 = [], 0
    for c in range(n):
        p = next((r for r in range(r0, len(R)) if not iszero(R[r][c])), None)
        if p is None:
            continue
        R[r0], R[p] = R[p], R[r0]
        iv = inv(R[r0][c])
        R[r0] = [mul(iv, x) for x in R[r0]]
        for r in range(len(R)):
            if r != r0 and not iszero(R[r][c]):
                f = R[r][c]
                R[r] = [sub(x, mul(f, y)) for x, y in zip(R[r], R[r0])]
        piv.append(c)
        r0 += 1
    basis = []
    for fc in [c for c in range(n) if c not in piv]:
        v = [ZERO] * n
        v[fc] = ONE
        for i, pc in enumerate(piv):
            v[pc] = scal(-1, R[i][fc])
        basis.append(v)
    return basis


# ------------------------------------------------------------------ Weil representation
XS = range(1, 6)
TU = [[zp(5 * x * x) if x == y else ZERO for x in XS] for y in XS]
TW = [[sub(zp(x * y), zp(-x * y)) for x in XS] for y in XS]
TL = mm(mm(TW, TU), minv(TW))
GG = mm(mm(TU, TL), TU)
GP = mm(pw(TU, 2), pw(TL, 6))
assert is_identity(pw(GG, 2)) and is_identity(pw(GP, 3)) and is_identity(pw(mm(GG, GP), 5))
assert trace(GG) == Zc(1) and trace(GP) == Zc(-1)

MONS = list(itertools.combinations_with_replacement(range(5), 3))


def lin_mul(p, q):
    r = {}
    for k1, v1 in p.items():
        for k2, v2 in q.items():
            k = tuple(sorted(k1 + k2))
            r[k] = add(r.get(k, ZERO), mul(v1, v2))
    return r


def subst_mon(m, A):
    p = {(): ONE}
    for i in m:
        p = lin_mul(p, {(j,): A[i][j] for j in range(5) if not iszero(A[i][j])})
    return p


def action_matrix(A):
    M = [[ZERO] * len(MONS) for _ in MONS]
    for c, m in enumerate(MONS):
        for k, v in subst_mon(m, A).items():
            M[MONS.index(k)][c] = v
    return M


def invariants(mats):
    rows = []
    for A in mats:
        M = action_matrix(A)
        rows += [[sub(M[i][j], ONE if i == j else ZERO) for j in range(35)] for i in range(35)]
    return nullspace(rows, 35)


KLEIN = invariants([TU, TL])
assert len(KLEIN) == 1
KLEIN = KLEIN[0]
assert len(invariants([GG, GP])) == 2
# the invariant cubic is w0^2 w2 + w0 w3^2 + w1^2 w4 - w1 w2^2 + w3 w4^2
WEIL = {(0, 0, 2): 1, (0, 3, 3): 1, (1, 1, 4): 1, (1, 2, 2): -1, (3, 4, 4): 1}
assert all((KLEIN[i] == Zc(WEIL.get(m, 0))) for i, m in enumerate(MONS))

# ------------------------------------------------------------------ the pencil side


def mobius_point(a, b, c, d, w):
    if w is None:
        return None if c == 0 else (a * pow(c, 3, 5)) % 5
    den = (c * w + d) % 5
    if den == 0:
        return None
    return ((a * w + b) * pow(den, 3, 5)) % 5


def _label(w):
    return 0 if w is None else w + 1


_REPS, _SEEN = [], set()
for _a, _b, _c, _d in itertools.product(range(5), repeat=4):
    if (_a * _d - _b * _c) % 5 != 1:
        continue
    _key = frozenset([(_a, _b, _c, _d), ((-_a) % 5, (-_b) % 5, (-_c) % 5, (-_d) % 5)])
    if _key in _SEEN:
        continue
    _SEEN.add(_key)
    _REPS.append((_a, _b, _c, _d))
PERMS = [tuple(_label(mobius_point(*r, None if i == 0 else i - 1)) for i in range(6))
         for r in _REPS]
assert len(PERMS) == 60


def coordinate_matrix(p):
    """(R y)_i = x(p(i + 1)) for x = (-(y_0 + ... + y_4), y_0, ..., y_4)."""
    M = [[ZERO] * 5 for _ in range(5)]
    for i in range(5):
        if p[i + 1] == 0:
            M[i] = [scal(-1, ONE)] * 5
        else:
            M[i][p[i + 1] - 1] = ONE
    return M


def choose_generators():
    for s_ in PERMS:
        S = coordinate_matrix(s_)
        if is_identity(S) or not is_identity(mm(S, S)):
            continue
        for t_ in PERMS:
            T = coordinate_matrix(t_)
            if is_identity(T) or not is_identity(pw(T, 3)):
                continue
            if is_identity(pw(mm(S, T), 5)):
                return S, T
    raise AssertionError


S, T = choose_generators()


def intertwiner_equations(A, B):
    rows = []
    for i in range(5):
        for j in range(5):
            row = [ZERO] * 25
            for k in range(5):
                row[i * 5 + k] = add(row[i * 5 + k], A[k][j])
                row[k * 5 + j] = sub(row[k * 5 + j], B[i][k])
            rows.append(row)
    return rows


NS = nullspace(intertwiner_equations(S, GG) + intertwiner_equations(T, GP), 25)
assert len(NS) == 1
PM = [[NS[0][i * 5 + j] for j in range(5)] for i in range(5)]
SCALE = 1
for r in PM:
    for e in r:
        for x in e:
            SCALE = lcm(SCALE, x.denominator)
PM = [[scal(SCALE, e) for e in r] for r in PM]
PINV = minv(PM)
MINV = 1
for r in PINV:
    for e in r:
        for x in e:
            MINV = lcm(MINV, x.denominator)
assert MINV == 1518

# ------------------------------------------------------------------ symbolic identities
Z = sp.Symbol("z")
PHI = sum(Z ** i for i in range(11))
Y = sp.symbols("y0:5")


def tosym(e):
    return sum(sp.Rational(e[i].numerator, e[i].denominator) * Z ** i for i in range(10))


def red(e):
    return sp.expand(sp.rem(sp.expand(e), PHI, Z))


def cof(e):
    q, r = sp.div(sp.Poly(sp.expand(e), Z), sp.Poly(PHI, Z))
    assert r.is_zero
    return sp.expand(q.as_expr())


P_SYM = sp.Matrix(5, 5, lambda i, j: tosym(PM[i][j]))
N_SYM = sp.Matrix(5, 5, lambda i, j: sp.expand(MINV * tosym(PINV[i][j])))
W = P_SYM * sp.Matrix(Y)
TERMS = [W[0] ** 2 * W[2], W[0] * W[3] ** 2, W[1] ** 2 * W[4], W[1] * W[2] ** 2, W[3] * W[4] ** 2]
TERM_RED = [red(e) for e in TERMS]
TERM_COF = [cof(e - r) for e, r in zip(TERMS, TERM_RED)]
X6 = [-sum(Y)] + list(Y)


def chi5(n):
    n %= 5
    return 0 if n == 0 else (1 if n in (1, 4) else -1)


LAB = ["inf", 0, 1, 2, 3, 4]
SG = [[0 if p == q else (1 if "inf" in (p, q) else chi5(p - q)) for q in LAB] for p in LAB]
S_H = sum(v ** 3 for v in X6)
C_H = sum(SG[i][j] * SG[j][k] * SG[k][i] * X6[i] * X6[j] * X6[k]
          for i, j, k in itertools.combinations(range(6), 3))
GAUSS = sum((1 if pow(x, 5, 11) == 1 else -1) * Z ** x for x in range(1, 11))
KW_RED = TERM_RED[0] + TERM_RED[1] + TERM_RED[2] - TERM_RED[3] + TERM_RED[4]
# kappa: compare coefficients of the reduced pull-back with s and c
SP, CP, KP = (sp.Poly(sp.expand(e), *Y) for e in (S_H, C_H, 27 * KW_RED))


def _coeff(poly, m):
    return poly.coeff_monomial(m)


_MONOS = [sp.Mul(*[Y[i] for i in m]) for m in MONS]
for _m1, _m2 in itertools.combinations(_MONOS, 2):
    _det = 9 * _coeff(SP, _m1) * _coeff(CP, _m2) - 9 * _coeff(SP, _m2) * _coeff(CP, _m1)
    if _det != 0:
        break
# 27 KW = kappa * 9 s + beta * c : solve at two monomials (integer determinant)
KAPPA = red((_coeff(KP, _m1) * _coeff(CP, _m2) - _coeff(KP, _m2) * _coeff(CP, _m1)) / _det)
BETA = red((9 * _coeff(SP, _m1) * _coeff(KP, _m2) - 9 * _coeff(SP, _m2) * _coeff(KP, _m1)) / _det)
assert red(BETA - KAPPA * (4 - GAUSS)) == 0
assert all(c.is_integer for c in sp.Poly(KAPPA, Z).coeffs())
FINAL_COF = cof(27 * KW_RED - KAPPA * (9 * S_H + (4 - GAUSS) * C_H))
GAUSS_COF = cof(GAUSS ** 2 + 11)
NP_COF = [[cof((N_SYM * P_SYM)[i, j] - (MINV if i == j else 0)) for j in range(5)] for i in range(5)]
PN_COF = [[cof((P_SYM * N_SYM)[i, j] - (MINV if i == j else 0)) for j in range(5)] for i in range(5)]


def lean(e):
    s = sp.sstr(sp.expand(e)).replace("**", " ^ ")
    for i in range(5):
        s = s.replace(f"y{i}", f"y {i}")
    return s.replace("z", "ζ")


def mat(M):
    return "!![" + ";\n      ".join(", ".join(lean(M[i, j]) for j in range(5)) for i in range(5)) + "]"


PHI_LEAN = "ζ ^ 10 + ζ ^ 9 + ζ ^ 8 + ζ ^ 7 + ζ ^ 6 + ζ ^ 5 + ζ ^ 4 + ζ ^ 3 + ζ ^ 2 + ζ + 1 = 0"
GAUSS_LEAN = " + ".join(f"{'' if pow(x, 5, 11) == 1 else '-'}ζ ^ {x}" for x in range(1, 11)).replace("+ -", "- ")
TERM_PAIRS = [(0, 0, 2), (0, 3, 3), (1, 1, 4), (1, 2, 2), (3, 4, 4)]
TERM_LEAN = ["W 0 ^ 2 * W 2", "W 0 * W 3 ^ 2", "W 1 ^ 2 * W 4", "W 1 * W 2 ^ 2", "W 3 * W 4 ^ 2"]

UNFOLD = ("kleinIntertwiner, mulVec, dotProduct, Fin.sum_univ_five, of_apply, cons_val',\n"
          "    cons_val_zero, cons_val_one, cons_val_two, cons_val_three, cons_val_four, empty_val',\n"
          "    cons_val_fin_one, head_cons, cons_val_succ, vecHead, vecTail, Fin.isValue")


def coord_defs():
    return "".join(f"""/-- Coordinate {k} of the intertwiner applied to `y`. -/
def kleinCoordinate{k} (ζ : R) (y : Fin 5 → R) : R :=
  {lean(W[k])}

""" for k in range(5))


def data_module():
    return f'''import TavisRuddFiniteGeom.Papers.IcosahedralCubicPencil.InvariantCubicCertificate

/-!
# Klein's members: data

This module is generated by `verification/generate_klein_certificate.py`.

Let `R` be a commutative ring and `ζ ∈ R` a root of `ζ¹⁰ + ζ⁹ + ⋯ + ζ + 1` (a primitive
eleventh root of unity).  `gaussSumEleven ζ = ∑_x (x/11) ζ^x` is the quadratic Gauss
sum, a square root of `-11` (`gaussSumEleven_sq`).  The Weil representation of
`PSL₂(F₁₁)` on the odd functions on `F₁₁` (basis `e_x = δ_x - δ_{{-x}}`,
`x = 1, …, 5`) preserves the cubic `kleinWeilCubic`, which the signed relabelling
`kleinRelabel` turns into Klein's cubic `∑_{{i ∈ ℤ/5}} w_i² w_{{i+1}}`
(`kleinCubicForm_kleinRelabel`).  `kleinIntertwiner ζ` intertwines the action of
`A₅ ≅ PSL₂(F₅)` on the coordinates `y` of `H` with the subgroup `A₅ = ⟨ulu, u²l⁶⟩`
of the Weil representation; it is computed by the generator, and the identities in
`KleinPullback` and `KleinIntertwinerInverse` are checked by Lean.  `kleinScale ζ` is
the scale `κ` of the pulled-back cubic.
-/

namespace {NAMESPACE}

open Matrix

variable {{R : Type*}} [CommRing R]

/-- The quadratic Gauss sum `∑_{{x ∈ F₁₁^×}} (x/11) ζ^x`. -/
def gaussSumEleven (ζ : R) : R :=
  {GAUSS_LEAN}

/-- The `PSL₂(F₁₁)`-invariant cubic in the Weil coordinates. -/
def kleinWeilCubic (w : Fin 5 → R) : R :=
  w 0 ^ 2 * w 2 + w 0 * w 3 ^ 2 + w 1 ^ 2 * w 4 - w 1 * w 2 ^ 2 + w 3 * w 4 ^ 2

/-- Klein's cubic `∑_{{i ∈ ℤ/5}} w_i² w_{{i+1}}`. -/
def kleinCubicForm (w : Fin 5 → R) : R :=
  ∑ i : Fin 5, w i ^ 2 * w (i + 1)

/-- The signed relabelling from Weil coordinates to Klein's coordinates. -/
def kleinRelabel (w : Fin 5 → R) : Fin 5 → R :=
  ![w 0, w 2, -w 1, w 4, w 3]

set_option maxHeartbeats 4000000 in
/-- The intertwiner from the coordinates of `H` to the Weil coordinates. -/
def kleinIntertwiner (ζ : R) : Matrix (Fin 5) (Fin 5) R :=
  {mat(P_SYM)}

set_option maxHeartbeats 4000000 in
/-- `1518` times the inverse of the intertwiner. -/
def kleinIntertwinerInverse (ζ : R) : Matrix (Fin 5) (Fin 5) R :=
  {mat(N_SYM)}

{coord_defs()}
set_option maxHeartbeats 4000000 in
/-- The intertwiner applied to `y`, coordinate by coordinate. -/
theorem kleinIntertwiner_mulVec (ζ : R) (y : Fin 5 → R) :
    kleinIntertwiner ζ *ᵥ y = ![kleinCoordinate0 ζ y, kleinCoordinate1 ζ y,
      kleinCoordinate2 ζ y, kleinCoordinate3 ζ y, kleinCoordinate4 ζ y] := by
  funext i
  fin_cases i <;>
    simp [kleinIntertwiner, kleinCoordinate0, kleinCoordinate1, kleinCoordinate2,
      kleinCoordinate3, kleinCoordinate4, mulVec, dotProduct, Fin.sum_univ_five] <;> ring

/-- The scale `κ` of the pulled-back cubic. -/
def kleinScale (ζ : R) : R :=
  {lean(KAPPA)}

/-- `g² = -11` for the Gauss sum `g`. -/
theorem gaussSumEleven_sq (ζ : R) (hζ : {PHI_LEAN}) :
    gaussSumEleven ζ ^ 2 = -11 := by
  unfold gaussSumEleven
  linear_combination ({lean(GAUSS_COF)}) * hζ

/-- The relabelling carries the Weil cubic to Klein's cubic. -/
theorem kleinCubicForm_kleinRelabel (w : Fin 5 → R) :
    kleinCubicForm (kleinRelabel w) = kleinWeilCubic w := by
  simp [kleinCubicForm, kleinRelabel, kleinWeilCubic, Fin.sum_univ_five]
  ring

end {NAMESPACE}
'''


def term_module(k):
    a, b, c = TERM_PAIRS[k]
    return f'''import TavisRuddFiniteGeom.Papers.IcosahedralCubicPencil.KleinMemberData

/-!
# Klein's members: the pulled-back monomial `w_{a} w_{b} w_{c}`

This module is generated by `verification/generate_klein_certificate.py`.  With
`w = kleinIntertwiner ζ · y`, it reduces the monomial `w_{a} w_{b} w_{c}` of
`kleinWeilCubic` modulo the cyclotomic relation, to a polynomial of degree at most
nine in `ζ`, by `linear_combination` with a generated cofactor.
-/

namespace {NAMESPACE}

open Matrix

variable {{R : Type*}} [CommRing R]

set_option maxHeartbeats 40000000 in
set_option maxRecDepth 200000 in
/-- The reduced form of the pulled-back monomial `w_{a} w_{b} w_{c}`. -/
theorem kleinPullbackTerm{k} (ζ : R) (hζ : {PHI_LEAN}) (y : Fin 5 → R) :
    kleinCoordinate{a} ζ y * kleinCoordinate{b} ζ y * kleinCoordinate{c} ζ y =
      {lean(TERM_RED[k])} := by
  unfold {" ".join(f"kleinCoordinate{i}" for i in sorted({a, b, c}))}
  linear_combination ({lean(TERM_COF[k])}) * hζ

end {NAMESPACE}
'''


def inverse_module():
    def proofs(cofs):
        return "\n".join(f"  · linear_combination ({lean(cofs[i][j])}) * hζ"
                         for i in range(5) for j in range(5))
    return f'''import TavisRuddFiniteGeom.Papers.IcosahedralCubicPencil.KleinMemberData

/-!
# Klein's members: the inverse of the intertwiner

This module is generated by `verification/generate_klein_certificate.py`.
`kleinIntertwinerInverse ζ` is `1518 = 2 · 3 · 11 · 23` times an inverse of
`kleinIntertwiner ζ`, on both sides, modulo the cyclotomic relation.
-/

namespace {NAMESPACE}

open Matrix

variable {{R : Type*}} [CommRing R]

set_option maxHeartbeats 40000000 in
set_option maxRecDepth 200000 in
/-- `N P = 1518`. -/
theorem kleinIntertwiner_left_inverse (ζ : R) (hζ : {PHI_LEAN}) :
    kleinIntertwinerInverse ζ * kleinIntertwiner ζ = (1518 : R) • (1 : Matrix (Fin 5) (Fin 5) R) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [kleinIntertwinerInverse, kleinIntertwiner, Matrix.mul_apply, Fin.sum_univ_five]
{proofs(NP_COF)}

set_option maxHeartbeats 40000000 in
set_option maxRecDepth 200000 in
/-- `P N = 1518`. -/
theorem kleinIntertwiner_right_inverse (ζ : R) (hζ : {PHI_LEAN}) :
    kleinIntertwiner ζ * kleinIntertwinerInverse ζ = (1518 : R) • (1 : Matrix (Fin 5) (Fin 5) R) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [kleinIntertwinerInverse, kleinIntertwiner, Matrix.mul_apply, Fin.sum_univ_five]
{proofs(PN_COF)}

end {NAMESPACE}
'''


def pullback_module():
    imports = "\n".join(f"import {NAMESPACE}.KleinPullbackTerm{k}" for k in range(5))
    return f'''{imports}

/-!
# Klein's members: the pulled-back cubic

This module is generated by `verification/generate_klein_certificate.py`.
`kleinIntertwiner_cubic`: for `w = kleinIntertwiner ζ · y`,
`27 · kleinWeilCubic(w) = κ (9 s + (4 - g) c)` at the point of `H` with coordinates
`y`, where `g` is the Gauss sum and `κ = kleinScale ζ`.  The five monomials are the
reduced forms of `KleinPullbackTerm0` to `KleinPullbackTerm4`.
-/

namespace {NAMESPACE}

open Matrix

variable {{R : Type*}} [CommRing R]

set_option maxHeartbeats 40000000 in
set_option maxRecDepth 200000 in
/-- `27 · kleinWeilCubic(P y) = κ (9 s + (4 - g) c)` on `H`. -/
theorem kleinIntertwiner_cubic (ζ : R) (hζ : {PHI_LEAN}) (y : Fin 5 → R) :
    27 * kleinWeilCubic (kleinIntertwiner ζ *ᵥ y) =
      kleinScale ζ * (9 * powerSumCubic (sumZeroLift y) +
        (4 - gaussSumEleven ζ) * paleyTriangleCubic (sumZeroLift y)) := by
  have h0 := kleinPullbackTerm0 ζ hζ y
  have h1 := kleinPullbackTerm1 ζ hζ y
  have h2 := kleinPullbackTerm2 ζ hζ y
  have h3 := kleinPullbackTerm3 ζ hζ y
  have h4 := kleinPullbackTerm4 ζ hζ y
  have hW : kleinWeilCubic (kleinIntertwiner ζ *ᵥ y) =
      kleinCoordinate0 ζ y * kleinCoordinate0 ζ y * kleinCoordinate2 ζ y +
      kleinCoordinate0 ζ y * kleinCoordinate3 ζ y * kleinCoordinate3 ζ y +
      kleinCoordinate1 ζ y * kleinCoordinate1 ζ y * kleinCoordinate4 ζ y -
      kleinCoordinate1 ζ y * kleinCoordinate2 ζ y * kleinCoordinate2 ζ y +
      kleinCoordinate3 ζ y * kleinCoordinate4 ζ y * kleinCoordinate4 ζ y := by
    rw [kleinIntertwiner_mulVec]
    simp only [kleinWeilCubic, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
      Matrix.cons_val_three, Matrix.cons_val_four, Matrix.head_cons]
    ring
  rw [hW, h0, h1, h2, h3, h4]
  simp only [kleinScale, gaussSumEleven, powerSumCubic, paleyTriangleCubic, sumZeroLift,
    Fin.sum_univ_six]
  norm_num [triangleSign, paleyMatrix]
  linear_combination ({lean(FINAL_COF)}) * hζ

end {NAMESPACE}
'''


MODULES = {"KleinMemberData.lean": data_module, "KleinIntertwinerInverse.lean": inverse_module,
           "KleinPullback.lean": pullback_module}
for _k in range(5):
    MODULES[f"KleinPullbackTerm{_k}.lean"] = (lambda k=_k: term_module(k))


def main() -> None:
    if len(sys.argv) != 2 or sys.argv[1] not in ("--write", "--check"):
        sys.exit("usage: generate_klein_certificate.py --write | --check")
    bad = []
    for name, make in MODULES.items():
        text = make()
        path = OUT / name
        if sys.argv[1] == "--write":
            path.write_text(text, encoding="utf-8")
        elif not path.is_file() or path.read_text(encoding="utf-8") != text:
            bad.append(name)
    if bad:
        sys.exit("MISMATCH: " + ", ".join(bad))
    print("OK")


if __name__ == "__main__":
    main()
