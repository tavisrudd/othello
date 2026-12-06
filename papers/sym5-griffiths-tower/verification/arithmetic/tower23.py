"""Exact certificate: the 3-isogeny crater of 176c2 at p = 23, read on X_0(3).

Pure Python (no Sage).  Checks, all exact:
  1. a_23(E) = 3 for E = 176c2: y^2 = x^3 - x^2 - 77x + 289; disc(Frob) = -83.
  2. Z[pi] = O_K for K = Q(sqrt -83); h(-83) = 3; the primes above 3 are
     non-principal with principal cube (Nm((5 + sqrt -83)/2) = 27).
  3. Over Q: the root curve R_t and quotient curve E_t of the family paper have
     j(E_t) = J1(t) = (t+27)(t+243)^3/t^3 and j(R_t) = J3(t) = (t+27)(t+3)^3/t
     at sample points, and J3(w) = j(176c2) at w = -729/11 (the seed of the
     nonzero 23-certificate).
  4. Over F_23: the forward-neighbour cubic of X_0(3) at each point of the
     chain t_0 = w, t_1, t_2 has exactly one F_23 root and an irreducible
     quadratic factor, and t_3 = t_0 (period three).
  5. The family root models along the crater have 21, 21, 27 points over F_23
     (t_2 carries the quadratic twist).  The two descending neighbours of t_2
     lie in F_529 \\ F_23; the family root model there is nonsingular with
     493 = 17*29 points over F_529 (the twist; the untwisted class has 567),
     replayed independently by the group law.
  6. Mod-7 Frobenius on Sym^5 T_7(R)(-2): eigenvalue 1 with multiplicity 2 on
     the crater over F_23, and no eigenvalue 1 at the descending points over
     F_529.  Hence H^1(Q_529, Sym^5 T_7(R_t')(-2)) = 0 (local vanishing).
Writes tower23.json next to this file.
"""
import json
from fractions import Fraction as Fr
from pathlib import Path

P = 23


# ---------- F_p and F_{p^2} = F_p(i) (i^2 = -1; -1 is a nonresidue mod 23) ----
class F2:
    __slots__ = ("a", "b")

    def __init__(self, a, b=0):
        self.a, self.b = a % P, b % P

    def __add__(s, o):
        o = o if isinstance(o, F2) else F2(o)
        return F2(s.a + o.a, s.b + o.b)

    __radd__ = __add__

    def __sub__(s, o):
        o = o if isinstance(o, F2) else F2(o)
        return F2(s.a - o.a, s.b - o.b)

    def __rsub__(s, o):
        return F2(o) - s

    def __neg__(s):
        return F2(-s.a, -s.b)

    def __mul__(s, o):
        o = o if isinstance(o, F2) else F2(o)
        return F2(s.a * o.a - s.b * o.b, s.a * o.b + s.b * o.a)

    __rmul__ = __mul__

    def __pow__(s, n):
        r, b = F2(1), s
        while n:
            if n & 1:
                r = r * b
            b = b * b
            n >>= 1
        return r

    def inv(s):
        return s ** (P * P - 2)

    def __truediv__(s, o):
        o = o if isinstance(o, F2) else F2(o)
        return s * o.inv()

    def __eq__(s, o):
        o = o if isinstance(o, F2) else F2(o)
        return s.a == o.a and s.b == o.b

    def __hash__(s):
        return hash((s.a, s.b))

    def in_base(s):
        return s.b == 0

    def __repr__(s):
        return f"{s.a}" if s.b == 0 else f"{s.a}+{s.b}i"


FIELD2 = [F2(a, b) for a in range(P) for b in range(P)]
FIELD1 = [F2(a) for a in range(P)]


def is_square(x, q):
    if x == F2(0):
        return 0
    return 1 if x ** ((q - 1) // 2) == F2(1) else -1


def count_points(A, B, field, q):
    """#E(F_q) for short Weierstrass y^2 = x^3 + A x + B."""
    n = 1
    for x in field:
        n += 1 + is_square(x * x * x + A * x + B, q)
    return n


# ---------- the family models (family paper, Section 2) ----------
def root_coeffs(t):
    d = t - 5
    return (-27 * d * d * (t + 3) * (t + 27), 54 * d ** 3 * (t + 27) * (t * t + 18 * t - 27))


def quot_coeffs(t):
    d = t - 5
    return (-27 * d * d * (t + 27) * (t + 243), 54 * d ** 3 * (t + 27) * (t * t - 486 * t - 19683))


def jinv(A, B):
    return 1728 * 4 * A ** 3 / (4 * A ** 3 + 27 * B ** 2)


def J1(t):
    return (t + 27) * (t + 243) ** 3 / t ** 3


def J3(t):
    return (t + 27) * (t + 3) ** 3 / t


def main():
    out = {}
    # 1. a_23 of 176c2 (general Weierstrass with a2 = -1: count directly)
    n = 1
    for x in range(P):
        r = (x ** 3 - x * x - 77 * x + 289) % P
        n += 1 + (0 if r == 0 else (1 if pow(r, (P - 1) // 2, P) == 1 else -1))
    a23 = P + 1 - n
    out["E_F23_points"] = n
    out["a23"] = a23
    out["frob_disc"] = a23 * a23 - 4 * P
    assert a23 == 3 and a23 * a23 - 4 * P == -83

    # 2. class group of disc -83 by reduced forms; norms from x^2+xy+21y^2
    forms = []
    D = -83
    for a in range(1, 7):
        for b in range(-a + 1, a + 1):
            if (b * b - D) % (4 * a) == 0:
                c = (b * b - D) // (4 * a)
                if c >= a and not (b < 0 and (a == c)):
                    forms.append((a, b, c))
    out["reduced_forms_-83"] = forms
    assert len(forms) == 3
    norms = {x * x + x * y + 21 * y * y for x in range(-20, 21) for y in range(-5, 6)}
    out["norm_3_principal"] = 3 in norms
    reps9 = sorted({(x, y) for x in range(-20, 21) for y in range(-5, 6) if x * x + x * y + 21 * y * y == 9})
    out["norm_9_elements"] = reps9  # only +-3: p^2 not principal
    assert 3 not in norms and set(reps9) == {(3, 0), (-3, 0)}
    # alpha = (5 + sqrt -83)/2 = 2 + omega, omega = (1 + sqrt -83)/2: x=2,y=1
    assert 2 * 2 + 2 * 1 + 21 == 27
    out["alpha_norm"] = 27  # alpha not divisible by 3 (y = 1), so alpha O_K = p^3

    # 3. moduli identities over Q
    samples = [Fr(7), Fr(-11), Fr(13, 5), Fr(-729, 11)]
    for t in samples:
        assert jinv(*quot_coeffs(t)) == J1(t)
        assert jinv(*root_coeffs(t)) == J3(t)
        assert J1(Fr(729) / t) == J3(t)  # Fricke
    w = Fr(-729, 11)
    jE = Fr(-199794688, 1331)
    # j of 176c2 from its own model: c4, c6 for [0,-1,0,-77,289]
    a1, a2, a3, a4, a6 = 0, -1, 0, -77, 289
    b2, b4, b6 = a1 * a1 + 4 * a2, 2 * a4 + a1 * a3, a3 * a3 + 4 * a6
    b8 = a1 * a1 * a6 + 4 * a2 * a6 - a1 * a3 * a4 + a2 * a3 * a3 - a4 * a4
    c4 = b2 * b2 - 24 * b4
    disc = -b2 * b2 * b8 - 8 * b4 ** 3 - 27 * b6 * b6 + 9 * b2 * b4 * b6
    assert Fr(c4 ** 3, disc) == jE and disc == -(2 ** 8) * 11 ** 3
    assert J3(w) == jE
    out["J3(w)=j(176c2)"] = True
    out["J1(w)"] = str(J1(w))

    # 4. the crater chain over F_23
    def fwd_cubic_roots(t):
        """Roots in F_529 of numerator(J1(s) - J3(t)) other than the backtrack 729/t."""
        jt = J3(t)
        back = F2(729) / t
        roots = []
        for s in FIELD2:
            if s == F2(0):
                continue
            if (s + 27) * (s + 243) ** 3 - jt * s ** 3 == F2(0):
                roots.append(s)
        # the quartic is monic of degree four: four distinct roots in F_529 means it is
        # separable and split over F_529
        assert len(roots) == 4
        return roots, back

    t0 = F2(-729) / F2(11)
    chain = [t0]
    steps = []
    t = t0
    for k in range(3):
        roots, back = fwd_cubic_roots(t)
        assert back in roots
        fwd = [s for s in roots if s != back]
        rat = [s for s in fwd if s.in_base()]
        irr = [s for s in fwd if not s.in_base()]
        assert len(rat) == 1 and len(irr) == 2, (k, roots)
        # the two irrational roots are Frobenius conjugates
        assert irr[0] ** P == irr[1]
        steps.append({"t": repr(t), "backtrack": repr(back), "forward_F23": repr(rat[0]),
                      "descending_F529": [repr(s) for s in irr]})
        t = rat[0]
        chain.append(t)
    out["chain"] = [repr(s) for s in chain]
    out["steps"] = steps
    assert chain[3] == chain[0]
    out["period_three"] = True

    # traces along the crater and eligibility of descending root curves over F_529
    crater = []
    for s in chain[:3]:
        A, B = root_coeffs(s)
        crater.append({"t": repr(s), "j_R": repr(jinv(A, B)),
                       "#R(F23)": count_points(A, B, FIELD1, P)})
    out["crater_root_curves"] = crater
    # family models along the crater: t0, t1 carry the trace-3 curve (21 points),
    # t2 carries its quadratic twist (27 points); every crater model is nonsingular.
    assert [c["#R(F23)"] for c in crater] == [21, 21, 27]
    for s in chain[:3]:
        A, B = root_coeffs(s)
        assert not 4 * A ** 3 + 27 * B ** 2 == F2(0)

    desc = []
    q2 = P * P
    for s in [x for x in fwd_cubic_roots(chain[2])[0] if not x.in_base()]:
        A, B = root_coeffs(s)
        assert not 4 * A ** 3 + 27 * B ** 2 == F2(0)  # good reduction of R_t at t'
        npts = count_points(A, B, FIELD2, q2)
        jR = jinv(A, B)
        # independent replay by the group law: random points are killed by npts
        # and not by the other candidate order 567 of the F_529-isogeny class.
        orders_ok = group_law_replay(A, B, npts, 567 if npts != 567 else 493)
        desc.append({"t": repr(s), "j_R": repr(jR), "j_R_in_F23": jR.in_base(),
                     "#R(F529)": npts, "group_law_replay": orders_ok,
                     "seven_torsion_F529": npts % 7 == 0})
        for f in (s, s - 5, 5 * s - 729, s + 27, s + 3, s + 243):
            assert not f == F2(0)
    out["descending_points_at_t2"] = desc
    # the D-models are the twisted member (trace +37 over F_529, 493 = 17*29 points)
    assert all(d["#R(F529)"] == 493 and d["group_law_replay"] and not d["seven_torsion_F529"]
               for d in desc)

    # 6. mod-7 Frobenius on T = Sym^5 T_7(R)(-2) at the crater (F_23, trace 3)
    #    and at the descending points (F_529, trace 529 + 1 - 493 = 37).
    def sym5_eigs(trace, q):
        ev = [r for r in range(7) if (r * r - trace * r + q) % 7 == 0]
        assert len(ev) == 2 or (len(ev) == 1 and (trace * trace - 4 * q) % 7 == 0)
        u, v = (ev[0], ev[-1]) if len(ev) == 2 else (ev[0], ev[0])
        inv = pow(q * q, -1, 7)
        return sorted((pow(u, a, 7) * pow(v, 5 - a, 7) * inv) % 7 for a in range(6))

    crater_eigs = sym5_eigs(3, P)
    d_eigs = sym5_eigs(P * P + 1 - 493, P * P)
    out["T_mod7_frob_eigs_crater_F23"] = crater_eigs
    out["T_mod7_frob_eigs_descending_F529"] = d_eigs
    out["dim_T_mod7_invariants_crater"] = crater_eigs.count(1)
    out["dim_T_mod7_invariants_descending"] = d_eigs.count(1)
    assert crater_eigs.count(1) == 2 and d_eigs.count(1) == 0

    path = Path(__file__).with_name("tower23.json")
    path.write_text(json.dumps(out, indent=1, sort_keys=True) + "\n")
    print(json.dumps({k: out[k] for k in ("a23", "chain", "period_three",
                                           "dim_T_mod7_invariants_crater",
                                           "dim_T_mod7_invariants_descending")}))


def group_law_replay(A, B, n, other, trials=6):
    """Check n*Pt = O for several points and other*Pt != O for at least one."""
    def add(Pt, Qt):
        if Pt is None:
            return Qt
        if Qt is None:
            return Pt
        (x1, y1), (x2, y2) = Pt, Qt
        if x1 == x2:
            if (y1 + y2) == F2(0):
                return None
            lam = (3 * x1 * x1 + A) / (2 * y1)
        else:
            lam = (y2 - y1) / (x2 - x1)
        x3 = lam * lam - x1 - x2
        return (x3, lam * (x1 - x3) - y1)

    def mul(k, Pt):
        R = None
        while k:
            if k & 1:
                R = add(R, Pt)
            Pt = add(Pt, Pt)
            k >>= 1
        return R

    def sqrt(c):
        for y in FIELD2:
            if y * y == c:
                return y
        return None

    pts = []
    for x in FIELD2[::37]:
        rhs = x * x * x + A * x + B
        y = sqrt(rhs)
        if y is not None and not y == F2(0):
            pts.append((x, y))
        if len(pts) == trials:
            break
    killed = all(mul(n, Pt) is None for Pt in pts)
    distinguished = any(mul(other, Pt) is not None for Pt in pts)
    return bool(pts) and killed and distinguished


if __name__ == "__main__":
    main()
