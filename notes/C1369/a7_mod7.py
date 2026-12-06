"""C1369: trace of Frobenius at 7 of E_u for each residue class of u in P^1(F_7).

Model (papers/sym5-fano-family, eq. for E_u, and Lemma lem:local): for u = a/b in lowest terms,
D = a^2 - 5 b^2, N = 5 a^2 - 729 b^2, z = N/D, d' = -704/D, and
  E_u: y^2 = x^3 - 27 d'^2 (z+27)(z+243) x + 54 d'^3 (z+27)(z^2 - 486 z - 19683)
is a model with unit discriminant at 7 (the lemma's rescaling d = b^2 d').
Its reduction mod 7 depends only on (a : b) in P^1(F_7).
Replay: python3 -I notes/C1369/a7_mod7.py
"""

P = 7


def inv(x):
    return pow(x % P, P - 2, P)


def main():
    classes = [(a, 1) for a in range(P)] + [(1, 0)]
    for a, b in classes:
        D = (a * a - 5 * b * b) % P
        N = (5 * a * a - 729 * b * b) % P
        assert D != 0
        z = N * inv(D) % P
        d = (-704) * inv(D) % P
        A = (-27 * d * d * (z + 27) * (z + 243)) % P
        B = (54 * d**3 * (z + 27) * (z * z - 486 * z - 19683)) % P
        disc = (4 * A**3 + 27 * B * B) % P
        pts = 1 + sum(1 for x in range(P) for y in range(P) if (y * y - (x**3 + A * x + B)) % P == 0)
        a7 = P + 1 - pts
        label = "inf" if b == 0 else str(a)
        print(f"u={label} good={disc != 0} a7={a7} ordinary={a7 % P != 0}")


if __name__ == "__main__":
    main()
