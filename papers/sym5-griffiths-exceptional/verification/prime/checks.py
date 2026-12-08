#!/usr/bin/env python3
"""checks.py: exact arithmetic for a general coefficient prime l (standard library only).

G  gonality of the mod-l torsor (Corollary cor:gonality-torsor), primes 7 <= l <= 997:
   d_Y(l) = least d with (d|H|)^2 > 1 + |G| mu_Y/2, mu_Y = 4/3 - 2/l (branch datum (l, l, 6, 2));
   d_G(l) = least d with (d|H|)^2 > 4 + 2|G| (2/15) (signature bound of Lemma lem:signatures);
   |H| = l(l^2-1), |G| = l^6 |H|; the least value of min(d_Y, d_G) (claimed: 10, at l = 7), the genus
   1 + |G|(2/3 - 1/l) of the Galois closure at 7, and the Hurwitz-form threshold (least d with
   d^2 > l^5/(84(l^2-1))) for comparison.
L  local monodromy (Lemma lem:local-monodromy), primes 7 <= l <= 61: with g_0 = [[1,1],[0,1]],
   g_oo = [[1,3],[0,1]], g_-27 = [[1,1],[-1,0]], g_5 = -1 acting on Sym^5 F_l^2 (monomial basis):
   (Sym^5 g - 1)^5 != 0 and (Sym^5 g - 1)^6 = 0 for g_0, g_oo; g_-27 has order 6 and
   det(Sym^5 g_-27 - 1) != 0; Sym^5 g_5 = -1.
S  signatures (Lemma lem:signatures): all triples 3 <= a <= b <= c <= 60 with 0 < 1 - 1/a - 1/b - 1/c < 2/15.
X  genus >= 2 for the modular curves of the non-surjective mod-l images: Baran's formulas for
   X_0, X_sp^+, X_ns^+ and the bound 1 + (l^2-1)(l-6)/1440 - 7(l+1)/12 for exceptional images;
   the first prime from which all four are >= 2 up to 997 (the inequalities for all larger l
   are proved by hand); at l = 23, 31 the three Cartan/Borel genera are >= 2 and l = 7 mod 8.
Q  the congruence used in the certificate theorem at l (coset form): for primes l = 3 mod 4,
   7 <= l < 100000, either l = 1 mod 3 or l - 1 has a prime factor >= 5.  (Proved by hand;
   checked here.)
B  the coset step of the certificate theorem at l enumerated: for l in {7, 11, 17, 19, 23, 31,
   43, 47}, every subgroup D_K of F_l^* of index in {1,2,3,4}, every subgroup D_0 of D_K with
   D_K/D_0 a {2,3}-group, and every coset d D_0 in D_K: is there diag(a, b), a != b, with a^(3-i) b^(i-2) = 1 for some 0 <= i <= 5 and
   ab in d D_0?  Reports the failing (l, |D_K|, |D_0|, d) (17 is included as the case l = 1 mod 4
   where the coset form fails, to show the congruence is needed).
D  exact split determinant fibres for all primes 7 <= l < 300 (Lemma lem:split-det): verifies that
   every determinant D != 1 in F_l^* is realized by a distinct split pair with eigenvalue 1 on A_l,
   and that D = 1 is realized iff 3 | (l - 1) or 5 | (l - 1); lists the primes where D = 1 fails
   (including l = 23 for an arbitrary singleton {1}), and verifies that under a 6-smooth index
   hypothesis [F_l^* : D_0] the only failing singleton occurs when l - 1 is a power of 2 (l = 17, 257).
"""
import json
from fractions import Fraction


def is_prime(n):
    return n >= 2 and all(n % q for q in range(2, int(n ** 0.5) + 1))


def legendre(a, p):
    a %= p
    return 0 if a == 0 else (1 if pow(a, (p - 1) // 2, p) == 1 else -1)


def gonality():
    rows, least = [], None
    for l in range(7, 998):
        if not is_prime(l):
            continue
        H = l * (l * l - 1)
        G = l ** 6 * H
        boundY = 1 + G * (Fraction(4, 3) - Fraction(2, l)) / 2
        boundG = 4 + 2 * G * Fraction(2, 15)

        def least_d(bound):
            d = 1
            while (d * H) ** 2 <= bound:
                d += 1
            return d
        dY, dG = least_d(boundY), least_d(boundG)
        q = Fraction(l ** 5, 84 * (l * l - 1))
        dh = 1
        while dh * dh <= q:
            dh += 1
        if l <= 61:
            rows.append([l, dY, dG, dh])
        least = min(dY, dG) if least is None else min(least, dY, dG)
    G7 = 7 ** 6 * 7 * 48
    return {"least_min_dY_dG_7_to_997": least, "rows_l_le_61_[l,dY,dG,dHurwitz]": rows,
            "genus_galois_closure_7": str(1 + G7 * (Fraction(2, 3) - Fraction(1, 7)))}


def sym5(g, l):
    """Matrix of Sym^5 g on x^(5-i) y^i, g = [[a,b],[c,d]] acting by x -> a x + c y, y -> b x + d y."""
    a, b, c, d = g[0][0], g[0][1], g[1][0], g[1][1]
    def mul(p, r):
        out = [0] * (len(p) + len(r) - 1)
        for i, u in enumerate(p):
            for j, v in enumerate(r):
                out[i + j] = (out[i + j] + u * v) % l
        return out
    cols = []
    for i in range(6):
        poly = [1]
        for _ in range(5 - i):
            poly = mul(poly, [a, c])
        for _ in range(i):
            poly = mul(poly, [b, d])
        cols.append(poly)
    return [[cols[j][i] for j in range(6)] for i in range(6)]


def matmul(A, B, l):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) % l for j in range(len(B[0]))]
            for i in range(len(A))]


def det(A, l):
    A = [row[:] for row in A]
    n, r = len(A), 1
    for c in range(n):
        p = next((i for i in range(c, n) if A[i][c] % l), None)
        if p is None:
            return 0
        if p != c:
            A[c], A[p] = A[p], A[c]
            r = -r
        r = r * A[c][c] % l
        inv = pow(A[c][c], -1, l)
        for i in range(c + 1, n):
            f = A[i][c] * inv % l
            A[i] = [(x - f * y) % l for x, y in zip(A[i], A[c])]
    return r % l


def local_orders():
    bad = []
    I6 = [[int(i == j) for j in range(6)] for i in range(6)]
    for l in range(7, 62):
        if not is_prime(l):
            continue
        minus = lambda M: [[(M[i][j] - I6[i][j]) % l for j in range(6)] for i in range(6)]
        for g in ([[1, 1], [0, 1]], [[1, 3], [0, 1]]):
            N = minus(sym5(g, l))
            P = I6
            powers = []
            for _ in range(6):
                P = matmul(P, N, l)
                powers.append(any(any(row) for row in P))
            if not (powers[4] and not powers[5]):
                bad.append([l, "unipotent", g])
        g = [[1, 1], [l - 1, 0]]
        P, order = g, 1
        while P != [[1, 0], [0, 1]]:
            P = [[sum(P[i][k] * g[k][j] for k in range(2)) % l for j in range(2)] for i in range(2)]
            order += 1
        if order != 6 or det(minus(sym5(g, l)), l) == 0:
            bad.append([l, "order six", order])
        if sym5([[l - 1, 0], [0, l - 1]], l) != [[(l - 1) * I6[i][j] % l for j in range(6)] for i in range(6)]:
            bad.append([l, "minus one"])
    return {"failures": bad}


def signatures():
    out = []
    for a in range(3, 61):
        for b in range(a, 61):
            for c in range(b, 61):
                mu = 1 - Fraction(1, a) - Fraction(1, b) - Fraction(1, c)
                if 0 < mu < Fraction(2, 15):
                    out.append([a, b, c, str(mu)])
    return {"triples": out}


def genus_bounds():
    rows, ok_from = [], None
    for l in range(7, 998):
        if not is_prime(l):
            continue
        e1, e3 = legendre(-1, l), legendre(-3, l)
        g0 = Fraction(l - 6 - 3 * e1 - 4 * e3, 12)
        gsp = Fraction(l * l - 8 * l + 11 - 4 * e3, 24)
        gns = Fraction(l * l - 10 * l + 23 + 6 * e1 + 4 * e3, 24)
        gex = 1 + Fraction((l * l - 1) * (l - 6), 1440) - Fraction(7 * (l + 1), 12)
        good = min(g0, gsp, gns, gex) >= 2
        rows.append([l, str(g0), str(gsp), str(gns), str(gex), good])
        if good and ok_from is None:
            ok_from = l
        if not good:
            ok_from = None
    small = [[r[0], min(Fraction(r[1]), Fraction(r[2]), Fraction(r[3])) >= 2, r[0] % 8 == 7]
             for r in rows if r[0] in (23, 31)]
    return {"all_ge_2_from_prime": ok_from, "rows_l_le_61": [r for r in rows if r[0] <= 61],
            "l_23_31_[l,X0_Xsp_Xns_ge_2,l=7_mod_8]": small}


def congruence():
    bad = []
    for l in range(7, 100000):
        if l % 4 != 3 or not is_prime(l):
            continue
        if l % 3 == 1:
            continue
        m = l - 1
        for q in (2, 3):
            while m % q == 0:
                m //= q
        if m == 1:
            bad.append(l)
    return {"failures": bad}


def theorem_b():
    out = {}
    for l in (7, 11, 17, 19, 23, 31, 43, 47):
        g = next(x for x in range(2, l) if all(pow(x, (l - 1) // q, l) != 1
                                                for q in range(2, l) if (l - 1) % q == 0 and is_prime(q)))
        subgroup = lambda k: {pow(g, (l - 1) // k * j, l) for j in range(k)}  # order k
        good_dets = set()
        for a in range(1, l):
            for b in range(1, l):
                if a != b and any(pow(a, 3 - i, l) * pow(b, i - 2, l) % l == 1
                                  for i in range(6)):
                    good_dets.add(a * b % l)
        fails = []
        for idx in (1, 2, 3, 4):
            if (l - 1) % idx:
                continue
            nk = (l - 1) // idx
            DK = subgroup(nk)
            for n0 in range(1, nk + 1):
                if nk % n0:
                    continue
                r = nk // n0
                while r % 2 == 0:
                    r //= 2
                while r % 3 == 0:
                    r //= 3
                if r != 1:
                    continue
                D0 = subgroup(n0)
                for d in sorted(DK):
                    coset = {d * x % l for x in D0}
                    if not coset & good_dets:
                        fails.append([nk, n0, d])
        out[str(l)] = {"l_mod_4": l % 4, "failures": fails}
    return out


def split_det_fibres():
    det1_failures = []
    smooth6_singleton_failures = []
    for l in range(7, 300):
        if not is_prime(l):
            continue
        good_dets = set()
        for a in range(1, l):
            for b in range(1, l):
                if a != b and any(pow(a, 3 - i, l) * pow(b, i - 2, l) % l == 1
                                  for i in range(6)):
                    good_dets.add(a * b % l)
        assert good_dets >= set(range(2, l)), f"non-unit det failed at {l}"
        det1_ok = 1 in good_dets
        expected = ((l - 1) % 3 == 0) or ((l - 1) % 5 == 0)
        assert det1_ok == expected, f"det=1 mismatch at {l}"
        if not det1_ok:
            det1_failures.append(l)
            m = l - 1
            for q in (2, 3):
                while m % q == 0:
                    m //= q
            if m == 1:
                smooth6_singleton_failures.append(l)
    return {
        "prime_range": [7, 293],
        "all_nonunit_dets_realized": True,
        "det1_failures": det1_failures,
        "smooth6_singleton_failures": smooth6_singleton_failures,
    }


def main():
    print(json.dumps({"G": gonality(), "L": local_orders(), "S": signatures(), "X": genus_bounds(),
                      "Q": congruence(), "B": theorem_b(), "D": split_det_fibres()},
                     sort_keys=True, separators=(",", ":")))


if __name__ == "__main__":
    main()
