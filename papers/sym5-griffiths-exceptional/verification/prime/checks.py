#!/usr/bin/env python3
"""checks.py: exact arithmetic for a general coefficient prime l (standard library only).

G  gonality threshold for the curve of sections at l: d_min(l) = least d with
   d^2 > l^5/(84(l^2-1)), primes 7..199; the first prime with d_min >= 9.
X  genus >= 2 for the modular curves of the non-surjective mod-l images: Baran's formulas for
   X_0, X_sp^+, X_ns^+ and the bound 1 + (l^2-1)(l-6)/1440 - 7(l+1)/12 for exceptional images;
   the first prime from which all four are >= 2 up to 997 (the inequalities for all larger l
   are proved by hand).
Q  the congruence used in the certificate theorem at l (coset form): for primes l = 3 mod 4,
   7 <= l < 100000, either l = 1 mod 3 or l - 1 has a prime factor >= 5.  (Proved by hand;
   checked here.)
B  the coset step of the certificate theorem at l enumerated: for l in {7, 11, 17, 19, 23, 31,
   43, 47}, every subgroup D_K of F_l^* of index in {1,2,3,4}, every subgroup D_0 of D_K with
   D_K/D_0 a {2,3}-group, and every coset d D_0 in D_K: is there diag(a, b), a != b, with a^(3-i) b^(i-2) = 1 for some 0 <= i <= 5 and
   ab in d D_0?  Reports the failing (l, |D_K|, |D_0|, d) (17 is included as the case l = 1 mod 4
   where the coset form fails, to show the congruence is needed).
"""
import json
from fractions import Fraction


def is_prime(n):
    return n >= 2 and all(n % q for q in range(2, int(n ** 0.5) + 1))


def legendre(a, p):
    a %= p
    return 0 if a == 0 else (1 if pow(a, (p - 1) // 2, p) == 1 else -1)


def gonality():
    rows, first = [], None
    for l in range(7, 200):
        if not is_prime(l):
            continue
        q = Fraction(l ** 5, 84 * (l * l - 1))
        d = 1
        while d * d <= q:
            d += 1
        rows.append([l, d])
        if first is None and d >= 9:
            first = l
    return {"first_prime_with_dmin_ge_9": first, "dmin": rows}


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
    return {"all_ge_2_from_prime": ok_from, "rows_l_le_61": [r for r in rows if r[0] <= 61]}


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


def main():
    print(json.dumps({"G": gonality(), "X": genus_bounds(), "Q": congruence(), "B": theorem_b()},
                     sort_keys=True, separators=(",", ":")))


if __name__ == "__main__":
    main()
