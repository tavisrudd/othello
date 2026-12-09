#!/usr/bin/env python3
"""C1414: squaring exchanges the Rauschning--Slodowy adjacency operators B and -B.

Independent of the packet's check_slodowy.py: A5 is realised here as PSL(2,5)
(2x2 matrices over F_5 modulo +-1), not as even permutations of five letters.

Rauschning--Slodowy (Canad. Math. Bull. 45 (2002), Sec. 2, pp. 688--689): fix a
conjugacy class C of 12 elements of order five; g, g' in C are neighbours iff
g g' has order three; Delta(F)(g) = sum_{g' in N(g)} F(g') on inversion-odd
functions commutes with A5 and Delta^2 = 5.  Basis: one element of each inverse
pair (delta functions), the other element of the pair acting as the negative.
In that basis B[i][j] = [ord(g_i g_j) = 3] - [ord(g_i g_j^{-1}) = 3].

Checks (exact integers, stdlib only):
  1. |C| = 12, squaring maps C bijectively onto the other order-5 class C'.
  2. B is symmetric, zero diagonal, entries +-1 off the diagonal, B^2 = 5I
     (a symmetric conference matrix of order 6).
  3. Every conjugation acts on the basis by a signed permutation commuting with B.
  4. Squaring transport: B' built on C' in the basis s(g_i) equals -B.
  5. phi = (I+B)/2 and phi' = (I+B')/2 satisfy phi' = I - phi (golden reversal).
  6. The order-6 Paley conference matrix is signed-permutation equivalent to B
     (found by exhaustive search over the 6! * 2^6 signed permutations).
Usage: python3 -I c1414_slodowy_signswap.py [--json]
"""
import itertools
import json
import sys

P = 5


def mm(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(2)) % P for j in range(2)) for i in range(2))


def norm(a):
    """Canonical representative of +-a."""
    flat = [a[0][0], a[0][1], a[1][0], a[1][1]]
    neg = [(-x) % P for x in flat]
    f = min(tuple(flat), tuple(neg))
    return ((f[0], f[1]), (f[2], f[3]))


I2 = ((1, 0), (0, 1))


def inv(a):
    # det = 1, inverse is adjugate
    return norm(((a[1][1], (-a[0][1]) % P), ((-a[1][0]) % P, a[0][0])))


def order(a):
    b, k = a, 1
    while norm(b) != norm(I2):
        b, k = mm(a, b), k + 1
    return k


def main():
    G = sorted({norm(((a, b), (c, d))) for a, b, c, d in itertools.product(range(P), repeat=4)
                if (a * d - b * c) % P == 1})
    assert len(G) == 60
    u = norm(((1, 1), (0, 1)))
    C = sorted({norm(mm(mm(g, u), inv(g))) for g in G})
    Cs = sorted({norm(mm(c, c)) for c in C})
    assert len(C) == 12 and len(Cs) == 12 and not set(C) & set(Cs)
    assert all(order(c) == 5 for c in C + Cs)
    basis = sorted({min(c, inv(c)) for c in C})
    assert len(basis) == 6

    def adj(xs):
        n = len(xs)
        return [[(int(order(mm(xs[i], xs[j])) == 3) - int(order(mm(xs[i], inv(xs[j]))) == 3)) if i != j else
                 (int(order(mm(xs[i], xs[i])) == 3) - int(order(mm(xs[i], inv(xs[i]))) == 3))
                 for j in range(n)] for i in range(n)]

    def matmul(A, B):
        return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]

    B = adj(basis)
    sq_basis = [norm(mm(b, b)) for b in basis]
    Bp = adj(sq_basis)
    n = 6
    assert all(B[i][j] == B[j][i] for i in range(n) for j in range(n))
    assert all(B[i][i] == 0 for i in range(n))
    assert all(abs(B[i][j]) == 1 for i in range(n) for j in range(n) if i != j)
    assert matmul(B, B) == [[5 * (i == j) for j in range(n)] for i in range(n)]
    assert Bp == [[-x for x in r] for r in B], "squaring does not give -B"
    # phi' = I - phi  <=>  B' = -B (since (I+B')/2 = I - (I+B)/2 iff B' = -B)
    # signed permutation action of each conjugation
    for h in G:
        T = [[0] * n for _ in range(n)]
        for j, a in enumerate(basis):
            b = norm(mm(mm(h, a), inv(h)))
            rep = min(b, inv(b))
            T[basis.index(rep)][j] = 1 if rep == b else -1
        assert matmul(T, B) == matmul(B, T)
        # conjugation commutes with squaring, so it also commutes with B'
        assert matmul(T, Bp) == matmul(Bp, T)
    # Paley order 6 (q = 5) and an explicit signed-permutation equivalence to B
    sqr = {1, 4}
    Pal = [[0] * 6 for _ in range(6)]
    for j in range(1, 6):
        Pal[0][j] = Pal[j][0] = 1
    for x in range(5):
        for y in range(5):
            if x != y:
                Pal[x + 1][y + 1] = 1 if (x - y) % 5 in sqr else -1
    witness = None
    for perm in itertools.permutations(range(6)):
        for signs in itertools.product((1, -1), repeat=6):
            if all(signs[i] * signs[j] * Pal[perm[i]][perm[j]] == B[i][j] for i in range(6) for j in range(6)):
                witness = (perm, signs)
                break
        if witness:
            break
    assert witness is not None
    out = {
        "model": "A5 = PSL(2,5); class C = conjugates of [[1,1],[0,1]] mod +-1",
        "basis_matrices": [list(map(list, b)) for b in basis],
        "B": B,
        "B_squaring_transport": Bp,
        "B_is_symmetric_conference_order_6": True,
        "squaring_transport_equals_minus_B": True,
        "all_60_conjugations_signed_permutations_commuting_with_B": True,
        "paley6_signed_permutation_witness": {"perm": list(witness[0]), "signs": list(witness[1])},
    }
    if "--json" in sys.argv:
        print(json.dumps(out, indent=1, sort_keys=True))
    else:
        print("OK: B^2=5I, conjugations commute, squaring transport gives -B, Paley-6 equivalent")


if __name__ == "__main__":
    main()
