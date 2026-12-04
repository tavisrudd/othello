# Elementary checks for the Peng gift note. E = 176c2: y^2 = x^3 - x^2 - 77x + 289.
def ap(p):
    # a_p = p + 1 - #E(F_p) for odd good p, by Legendre-symbol counting
    cnt = 1
    for x in range(p):
        f = (x**3 - x**2 - 77*x + 289) % p
        if f == 0:
            cnt += 1
        elif pow(f, (p - 1) // 2, p) == 1:
            cnt += 2
    return p + 1 - cnt

l = 29
print("a_3,a_5,a_13,a_23,a_71,a_349 =", [ap(p) for p in (3, 5, 13, 23, 71, 349)])
sq = {x * x % l for x in range(1, l)}
print("disc at 5 =", ap(5)**2 - 20, "square mod 29?", (ap(5)**2 - 20) % l in sq)

def roots_mod(p, a):
    return sorted(x for x in range(l) if (x * x - a * x + p) % l == 0)

for p in (13, 23):
    r = roots_mod(p, ap(p))
    al, be = r
    inv = pow(p, -2, l)
    eig = [pow(al, 5 - k, l) * pow(be, k, l) * inv % l for k in range(6)]
    print(f"p={p}: residual roots {r}, twisted Sym^5 eigenvalues {eig}, squares {[e*e % l for e in eig]}")
    rat = al * pow(be, -1, l) % l
    print("   ratio", rat, "powers -5..5 (nonzero exp):", sorted({pow(rat, e, l) for e in range(-5, 6) if e}), "contains p mod 29?", p % l in {pow(rat, e, l) for e in range(-5, 6) if e})

# Peng Lemma 5.1.7(1), (Lambda4-2) criterion with element diag(a,1): a^{+-1},...,a^{+-(2r-1)} distinct, -a not among them
def crit(a, ell, r):
    S = [pow(a, e, ell) for e in range(-(2 * r - 1), 2 * r, 2)]
    return len(set(S)) == 2 * r and (-a) % ell not in S

print("criterion a=2, ell=29, r=3:", crit(2, 29, 3), sorted(pow(2, e, 29) for e in range(-5, 6, 2)))

def prim_root(ell):
    from sympy import primitive_root  # not used if unavailable
    return primitive_root(ell)

def is_prime(n):
    return n > 1 and all(n % d for d in range(2, int(n**0.5) + 1))

def gen(ell):
    fac = [q for q in range(2, ell) if (ell - 1) % q == 0 and is_prime(q)]
    for g in range(2, ell):
        if all(pow(g, (ell - 1) // q, ell) != 1 for q in fac):
            return g

# primitive-root version: smallest ell for which criterion holds for every ell' >= it, for r = 1..8
for r in range(1, 9):
    bad = [ell for ell in range(3, 400) if is_prime(ell) and not crit(gen(ell), ell, r)]
    print(f"r={r}: primes <400 where a primitive root fails: {bad}; 4r+2={4*r+2}, 2^(4r-2)={2**(4*r-2)}")

# residue orders at 2,3,11 (residue sizes 4,3,11 in F+=Q(sqrt3))
print("orders mod 29 of 4,3,11:", [next(k for k in range(1, 29) if pow(x, k, 29) == 1) for x in (4, 3, 11)])
# 349 data: 6*29 | 349^2-1 ; 7 | 350 ; 349 split in Q(sqrt3), inert in Q(sqrt-11)
leg = lambda a, p: pow(a % p, (p - 1) // 2, p)
print("349:", (349**2 - 1) % 174 == 0, 350 % 7 == 0, "(3/349)", leg(3, 349), "(-11/349)", leg(-11, 349))
print("29: (3/29)", leg(3, 29), "(-11/29)", leg(-11, 29), "-> 29 inert in both, split in F/F+")
print("13: (3/13)", leg(3, 13), "(-11/13)", leg(-11, 13))
print("det(1-Frob5|T29) check: 10044/125 mod 29 =", 10044 * pow(125, -1, 29) % 29)
