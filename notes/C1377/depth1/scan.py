"""C1377 depth-k scan: marking square class along the 3-isogeny tower, cheap certificate
conditions at all primes p = 2 mod 3 up to a bound, and the families t = c u^2.

Standard-library Python, exact integer and rational arithmetic.  Prints canonical JSON.
  python3 scan.py            -> scan.json   (BOUND = 600)
Conventions are those of papers/sym5-griffiths-density (verification/arithmetic/sibling.py):
  R_x: y^2 = x^3 + A x + B, A = -27 d^2 (x+3)(x+27), B = 54 d^3 (x+27)(x^2+18x-27), d = x-5
  J_3(x) = (x+27)(x+3)^3/x, J_1(x) = (x+27)(x+243)^3/x^3, Q_J(X) = (X+27)(X+243)^3 - J X^3
  delta(x) = -2 (x-5)(x^2-486x-19683)/(x+243), J_1(5) = 2^14 31^3/5^3
  T_p = {x != 0,-27 : Q_{J_3(x)} squarefree with exactly two roots in F_p}; f(x) = root != 729/x
  trace a = p + 1 - #R(F_p).

"Cheap certificate" (p, w): conditions (1), (3), (5) of Definition def:certificate in full
(the sibling sign through the closed form of Proposition prop:sibling-sign), the scalar
part of (2) (w a square, w(w+27)(w-5) != 0, and for both markings s: s != 1, s^2 != -3,
theta = 6/(s-1), theta^2+3theta+9 != 0, theta^3+3theta^2-27theta-54 != 0), and the necessary
condition 7 | p+1-a(R_w) for (4).  NOT checked here: smoothness of the cubic, separability
of Phi_s, the incidence open, and the nonvanishing (4) itself; see detector_p.py.
"""
from fractions import Fraction
import json
import sys

BOUND = 600
U_RANGE = range(1, 41)
CM_J = [0, 1728, -3375, 8000, -32768, 54000, 287496, -12288000, 16581375, -884736,
        -884736000, -147197952000, -262537412640768000]


def primes(lo, hi):
    return [p for p in range(lo, hi + 1) if all(p % q for q in range(2, int(p ** 0.5) + 1))]


class Prime:
    def __init__(self, p):
        self.p = p
        leg = [0] * p
        for x in range(1, p):
            leg[x * x % p] = 1
        self.leg = [0] + [1 if leg[x] else -1 for x in range(1, p)]
        self.sqrt = {}
        for x in range(p):
            self.sqrt.setdefault(x * x % p, x)
        inv = lambda a: pow(a % p, p - 2, p)
        self.inv = inv
        # traces of the root models
        self.a = {}
        for x in range(p):
            if x % p in (0, (-27) % p, 5 % p):
                continue
            d = x - 5
            A = -27 * d * d * (x + 3) * (x + 27) % p
            B = 54 * d ** 3 * (x + 27) * (x * x + 18 * x - 27) % p
            self.a[x] = -sum(self.leg[(z * z * z + A * z + B) % p] for z in range(p))
        # traces of the curves with j = 1728
        self.t1728 = set()
        seen = set()
        for b in range(1, p):
            cls = pow(b, (p - 1) // 4, p) if p % 4 == 1 else self.leg[b]
            if cls in seen:
                continue
            seen.add(cls)
            self.t1728.add(-sum(self.leg[(z * z * z + b * z) % p] for z in range(p)))
        self.J1 = {}
        self.j1inv = {}
        for y in range(1, p):
            j = (y + 27) * (y + 243) ** 3 * inv(y ** 3) % p
            self.J1[y] = j
            self.j1inv.setdefault(j, []).append(y)
        self.J3 = {x: (x + 27) * (x + 3) ** 3 * inv(x) % p for x in range(1, p)}
        self.f = {}
        for x in range(1, p):
            if x == (-27) % p:
                continue
            j = self.J3[x]
            if j in (0, 1728 % p):
                continue
            roots = self.j1inv.get(j, [])
            back = 729 * inv(x) % p
            if len(roots) == 2 and back in roots:
                self.f[x] = roots[0] if roots[1] == back else roots[1]
        self.J15 = 2 ** 14 * 31 ** 3 * inv(125) % p if p != 5 else None

    def cond_T(self, a):
        return a % 3 == 0 and a != 0 and a not in self.t1728

    def delta(self, x):
        p = self.p
        return -2 * (x - 5) * (x * x - 486 * x - 19683) * self.inv(x + 243) % p

    def sibling_sign(self, w):
        """varsigma at the step u -> w (closed form); None if the proposition does not apply."""
        p = self.p
        j = self.J1[w]
        if self.J15 is None or j in (0, 1728 % p, self.J15):
            return None
        roots = self.j1inv[j]
        if len(roots) != 2:
            return None
        return self.leg[5 * j * (j - self.J15) % p] * self.leg[self.delta(roots[0]) * self.delta(roots[1]) % p]

    def scalar_good(self, w):
        p = self.p
        if w * (w + 27) * (w - 5) % p == 0 or self.leg[w] != 1:
            return False
        s0 = self.sqrt[w]
        for s in (s0, p - s0):
            if s == 1 or (s * s + 3) % p == 0:
                return False
            th = 6 * self.inv(s - 1) % p
            if (th * th + 3 * th + 9) % p == 0 or (th ** 3 + 3 * th * th - 27 * th - 54) % p == 0:
                return False
        return True

    def cheap(self, w):
        a = self.a.get(w)
        return (a is not None and self.cond_T(a) and w in self.f and self.scalar_good(w)
                and (self.p + 1 - a) % 7 == 0 and self.sibling_sign(w) == -1)

    def cycle(self, x):
        """Forward orbit of x under f if x lies on a cycle of T-type, else None."""
        a = self.a.get(x)
        if a is None or not self.cond_T(a) or x not in self.f:
            return None
        out = [x]
        y = self.f[x]
        while y != x:
            if y not in self.f or len(out) > self.p:
                return None
            out.append(y)
            y = self.f[y]
        return out


def identities():
    """x = h^3/(h^2+9h+27), y = h(h^2+9h+27) parametrize the forward step: J_3(x) = J_1(y),
    y != 729/x, x y = h^4; and x y is a square whenever J_1(y) = J_3(x) != 1728."""
    ok_param = ok_fwd = ok_sq = ok_gen = True
    for n in range(-12, 13):
        for dn in (1, 2, 5, 7):
            h = Fraction(n, dn)
            q = h * h + 9 * h + 27
            if h == 0:
                continue
            x, y = h ** 3 / q, h * q
            ok_param &= (x + 27) * (x + 3) ** 3 / x == (y + 27) * (y + 243) ** 3 / y ** 3
            ok_fwd &= y != 729 / x
            ok_sq &= x * y == h ** 4
            den = y * y - 486 * y - 19683
            if den:
                ok_gen &= x * y == (y * y * (x * x + 18 * x - 27) / den) ** 2
    xs = [Fraction(n, 3) for n in range(-30, 31) if n]
    ok_j3 = all((x + 27) * (x + 3) ** 3 / x - 1728 == (x * x + 18 * x - 27) ** 2 / x for x in xs)
    ok_j1 = all((x + 27) * (x + 243) ** 3 / x ** 3 - 1728 == (x * x - 486 * x - 19683) ** 2 / x ** 3 for x in xs)
    return {"J_3(x) = J_1(y) on x = h^3/(h^2+9h+27), y = h(h^2+9h+27)": ok_param,
            "y != 729/x on the parametrization": ok_fwd,
            "x y = h^4": ok_sq,
            "x y = (y^2 (x^2+18x-27)/(y^2-486y-19683))^2": ok_gen,
            "J_3(x) - 1728 = (x^2+18x-27)^2/x": ok_j3,
            "J_1(x) - 1728 = (x^2-486x-19683)^2/x^3": ok_j1}


def direct_sibling(K, w):
    """Condition (5) at w by point counts over F_{p^2} = F_p[r]/(r^2 - n), no closed form."""
    p = K.p
    n = next(x for x in range(2, p) if K.leg[x] == -1)
    mul = lambda u, v: ((u[0] * v[0] + n * u[1] * v[1]) % p, (u[0] * v[1] + u[1] * v[0]) % p)
    add = lambda u, v: ((u[0] + v[0]) % p, (u[1] + v[1]) % p)
    sc = lambda c, u: (c * u[0] % p, c * u[1] % p)
    chi2 = lambda u: K.leg[(u[0] * u[0] - n * u[1] * u[1]) % p]
    j = K.J1[w]
    sib = []
    for a0 in range(p):
        for b0 in range(1, p):
            X = (a0, b0)
            X243 = add(X, (243, 0))
            lhs = mul(add(X, (27, 0)), mul(X243, mul(X243, X243)))
            if lhs == sc(j, mul(X, mul(X, X))):
                sib.append(X)
    counts = []
    for X in sib:
        d = add(X, (-5, 0))
        d2 = mul(d, d)
        A = sc(-27, mul(d2, mul(add(X, (3, 0)), add(X, (27, 0)))))
        quad = add(add(mul(X, X), sc(18, X)), (-27, 0))
        B = sc(54, mul(mul(d2, d), mul(add(X, (27, 0)), quad)))
        tot = p * p + 1
        for a0 in range(p):
            for b0 in range(p):
                z = (a0, b0)
                tot += chi2(add(add(mul(z, mul(z, z)), mul(A, z)), B))
        counts.append(tot)
    a = K.a[w]
    return {"siblings": [list(x) for x in sib], "nonresidue": n, "counts": counts,
            "twisted_count_p^2+1+(a^2-2p)": p * p + 1 + (a * a - 2 * p),
            "condition_5": len(sib) == 2 and all(c == p * p + 1 + (a * a - 2 * p) for c in counts)}


def main():
    ps = [p for p in primes(5, BOUND) if p != 7 and p % 3 == 2]
    P = {p: Prime(p) for p in ps}
    out = {"bound": BOUND, "identities": identities()}

    # 1. square class along f, and parity of the trace against the square class
    sq_viol = par_viol = steps = 0
    for p in ps:
        K = P[p]
        for x, y in K.f.items():
            steps += 1
            sq_viol += K.leg[x] != K.leg[y]
        for x, a in K.a.items():
            # a odd  =>  x a square (no 2-torsion => even permutation on R[2])
            par_viol += (a % 2 == 1 and K.leg[x] != 1)
    out["square_class"] = {"primes": len(ps), "steps_x_to_f(x)": steps,
                           "violations_chi(f(x))!=chi(x)": sq_viol,
                           "violations_a_odd_but_x_nonsquare": par_viol}

    # 2. cheap certificates by residue class of p mod 12
    per_prime = []
    tot = {"5": 0, "11": 0}
    first = {"5": [], "11": []}
    for p in ps:
        K = P[p]
        ws = [w for w in range(1, p) if K.cheap(w)]
        key = str(p % 12)
        tot[key] += len(ws)
        if ws:
            per_prime.append([p, p % 12, [[w, K.a[w], len(K.cycle(w))] for w in ws]])
            if len(first[key]) < 8:
                first[key].append(p)
    out["cheap_certificates"] = {"count_by_p_mod_12": tot, "first_primes_by_p_mod_12": first,
                                 "list_p_mod12_[w,a,period]": [r for r in per_prime if r[0] <= 131]}

    # 2b. the exhibited residue: every cheap condition at (53, -1), condition (5) directly
    K = P[53]
    w = 52
    cyc = K.cycle(w)
    out["exhibit_53"] = {"p": 53, "p_mod_12": 53 % 12, "w": w, "trace": K.a[w], "order": 54 - K.a[w],
                         "traces_j1728": sorted(K.t1728), "condition_T": K.cond_T(K.a[w]),
                         "scalar_good": K.scalar_good(w), "markings": [K.sqrt[w], 53 - K.sqrt[w]],
                         "cycle": cyc, "predecessor": cyc[-1], "cycle_traces": [K.a[x] for x in cyc],
                         "sibling_sign_closed_form": K.sibling_sign(w), "direct": direct_sibling(K, w)}

    # 2c. traces of the curves with j = 1728 modulo 8, p = 5 mod 12
    bad8 = 0
    for p in ps:
        if p % 4 == 1:
            allowed = {2, 6, 4} if p % 8 == 5 else {2, 6, 0}
            bad8 += not {a % 8 for a in P[p].t1728} <= allowed
    out["j1728_traces_mod_8"] = {"claim": "p = 5 mod 8: traces in {2,6,4} mod 8; p = 1 mod 8: in {2,6,0} mod 8",
                                 "violations": bad8}

    # 2d. members t = -u^2 whose root model has even trace at every prime of the range
    two = []
    for b in range(1, 61):
        for a_ in range(1, 61):
            if Fraction(a_, b).denominator != b:
                continue
            even = True
            hits = []
            for p in ps:
                K = P[p]
                if a_ % p == 0 or b % p == 0:
                    continue
                tb = -a_ * a_ * K.inv(b * b) % p
                if tb not in K.a:
                    continue
                if K.a[tb] % 2:
                    even = False
                    break
                cyc = K.cycle(tb)
                if cyc:
                    for k, x in enumerate(cyc):
                        if K.cheap(x):
                            hits.append([p, k, x, K.a[x]])
                            break
            if even:
                two.append([a_, b, len(hits), hits[:3]])
    out["t=-u^2_with_even_traces_[a,b,primes,first_hits[p,depth,w,a]]"] = two

    # 3. families t = c u^2: primes at which a cheap certificate lies on the cycle of t
    fams = {}
    for c in (-1, -3, 1, 2, 3, -2, 5):
        rows = []
        ever_square = 0
        for u in U_RANGE:
            t = c * u * u
            if t in (5, -27) or Fraction((t + 27) * (t + 3) ** 3, t) in CM_J:
                rows.append([u, "excluded"])
                continue
            hits = []
            for p in ps:
                K = P[p]
                tb = t % p
                if u % p == 0 or tb == 5 % p:
                    continue
                ever_square += K.leg[tb] == 1
                cyc = K.cycle(tb)
                if cyc is None:
                    continue
                for k, w in enumerate(cyc):
                    if K.cheap(w):
                        hits.append([p, k, w])
                        break
            d0 = [h for h in hits if h[1] == 0]
            rows.append([u, len(hits), sum(1 for h in hits if h[0] % 4 == 1),
                         sum(1 for h in hits if h[0] % 4 == 3), hits[0] if hits else None,
                         d0[0] if d0 else None])
        fams[str(c)] = {"pairs_(u,p)_with_t_a_square_mod_p": ever_square,
                        "members_without_cheap_certificate": [r[0] for r in rows if r[1] in (0, "excluded")],
                        "rows_[u,primes,p=1mod4,p=3mod4,first[p,depth,w],first_depth0]": rows[:12]}
    out["families_t=c*u^2"] = fams
    json.dump(out, sys.stdout, indent=1, sort_keys=True)
    sys.stdout.write("\n")


if __name__ == "__main__":
    main()
