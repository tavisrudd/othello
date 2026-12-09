"""C1422 transfer test T4 (exact; pure Python): the analogue of the Clebsch deep-hole locus for the
rational normal quartic.  Points of P^4(F_q) = binary quartics; the q + 1 points (a X + b Y)^4 are the
columns of a parity-check matrix of the [q+1, q-4, 6] doubly extended Reed-Solomon code.  U = points on
no plane through three of them (syndromes of no error of weight <= 3).  Invariants: I, J (J = catalecticant;
J = 0 is the chordal cubic)."""
import itertools, sys

def run(q):
    inv = lambda a: pow(a, -1, q)
    def norm(v):
        l = next(a for a in v if a); il = inv(l); return tuple(a * il % q for a in v)
    rnc = [norm(tuple(pow(a, 4 - i, q) * pow(b, i, q) % q for i in range(5))) for (a, b) in [(1, t) for t in range(q)] + [(0, 1)]]
    covered = set(rnc); sec = set(rnc)
    for u, v in itertools.combinations(rnc, 2):
        for l in range(q):
            sec.add(norm(tuple((a + l * b) % q for a, b in zip(u, v))))
    covered |= sec
    for u, v, w in itertools.combinations(rnc, 3):
        for l in range(q):
            for m in range(q):
                covered.add(norm(tuple((a + l * b + m * c) % q for a, b, c in zip(u, v, w))))
    def I(y): return (y[0]*y[4] - 4*y[1]*y[3] + 3*y[2]*y[2]) % q
    def J(y): return (y[0]*(y[2]*y[4] - y[3]*y[3]) - y[1]*(y[1]*y[4] - y[2]*y[3]) + y[2]*(y[1]*y[3] - y[2]*y[2])) % q
    total = (q**5 - 1) // (q - 1)
    U = []
    for lead in range(5):
        for rest in itertools.product(range(q), repeat=4 - lead):
            pt = (0,) * lead + (1,) + rest
            if pt not in covered: U.append(pt)
    onJ = [u for u in U if J(u) == 0]; offJ = [u for u in U if J(u)]
    chordal_pts = sum(1 for lead in range(5) for rest in itertools.product(range(q), repeat=4 - lead) if J((0,) * lead + (1,) + rest) == 0)
    inv_classes = {}
    for u in offJ:
        key = "I=0" if I(u) == 0 else f"I^3/J^2={pow(I(u), 3, q) * inv(pow(J(u), 2, q)) % q}"
        inv_classes[key] = inv_classes.get(key, 0) + 1
    print(f"q={q}: |P^4|={total}; on a rational chord or the curve: {len(sec)}; |U|={len(U)}; "
          f"U on the chordal cubic J=0: {len(onJ)} (chordal cubic has {chordal_pts} points, so tangent + imaginary-chord points = {chordal_pts - len(sec)}); "
          f"U off the chordal cubic: {len(offJ)} {dict(sorted(inv_classes.items()))}")

for q in [int(a) for a in sys.argv[1:]] or [7, 11, 13, 17, 19]:
    run(q)
