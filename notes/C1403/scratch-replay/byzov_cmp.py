"""Own computation: build Byzov's (2026, eq. 3.8) SRG(50,21,8,9) and write graph6 for it, for the
C1404 orbit representatives (and complements), and for Spence's 18 graphs. Canonicalise with nauty labelg outside."""
import sys

p = 7
# Byzov field: Z7[x]/(x^2 + 6x + 3): x^2 = -6x - 3 = x + 4
def mul(u, v):
    a, b = u; c, d = v
    # (a + b x)(c + d x) = ac + (ad + bc) x + bd x^2, x^2 = x + 4
    return ((a * c + 4 * b * d) % p, (a * d + b * c + b * d) % p)
els = [(a, b) for a in range(p) for b in range(p)]
sq = {mul(x, x) for x in els if x != (0, 0)}
assert len(sq) == 24
W_txt = "1, 3, 5, x+4, x+1, 2x+4, 6x+1, 6x+4, 6x+5, 2x+1, 3x+1, 4x+1, 5x+1, x+6, 4x, 4x+2, 3x+4, 5x, 3x+2, 5x+5, 2x+5"
def parse(t):
    t = t.strip(); a = b = 0
    for term in t.split("+"):
        if "x" in term:
            c = term.replace("x", ""); b = int(c) if c else 1
        else:
            a = int(term)
    return (a % p, b % p)
W = {parse(t) for t in W_txt.split(",")}
assert len(W) == 21
V = ["inf"] + els
n = 50
def adj0(u, v):
    if u == v or u == "inf" or v == "inf":
        return 0
    return 1 if ((u[0] - v[0]) % p, (u[1] - v[1]) % p) in sq else 0
A = [[0] * n for _ in range(n)]
for i, u in enumerate(V):
    for j, v in enumerate(V):
        if i != j:
            a = adj0(u, v)
            if (u in W) != (v in W):
                a = 1 - a
            A[i][j] = a
degs = {sum(r) for r in A}
print("Byzov graph degrees", degs, file=sys.stderr)

def g6(M):
    n = len(M); bits = []
    for j in range(1, n):
        for i in range(j):
            bits.append(M[i][j])
    while len(bits) % 6:
        bits.append(0)
    out = chr(63 + n)
    for k in range(0, len(bits), 6):
        out += chr(63 + int("".join(map(str, bits[k:k + 6])), 2))
    return out

def comp(M):
    return [[0 if i == j else 1 - M[i][j] for j in range(len(M))] for i in range(len(M))]

with open("all.g6", "w") as fh, open("all.labels", "w") as fl:
    fh.write(g6(A) + "\n"); fl.write("byzov\n")
    fh.write(g6(comp(A)) + "\n"); fl.write("byzov-complement\n")
    blocks = open("reps_p7.adj").read().split("# ")[1:]
    for b in blocks:
        lines = b.strip().split("\n")
        M = [[int(c) for c in r] for r in lines[1:]]
        fh.write(g6(M) + "\n"); fl.write("c1404 " + lines[0] + "\n")
        fh.write(g6(comp(M)) + "\n"); fl.write("c1404-complement " + lines[0] + "\n")
    rows = [r for r in open("spence/50-21-8-9").read().split("\n") if r and set(r) <= {"0", "1"} and len(r) == 50]
    assert len(rows) % 50 == 0
    for k in range(len(rows) // 50):
        M = [[int(c) for c in r] for r in rows[50 * k:50 * k + 50]]
        fh.write(g6(M) + "\n"); fl.write(f"spence {k + 1}\n")
print("spence graphs", len(rows) // 50, file=sys.stderr)
