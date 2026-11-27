#!/usr/bin/env python3
"""Check the (q, K) = (5, D_4) endpoint row added to (3.2g_0) by C1229.

Paper: papers/clebsch-factorization/clebsch_factorization.tex, proof of
lem:uniform-sheet-exclusion, small-field endpoint table (3.2g_0).

For q = 5 and q = 7 the script enumerates PGL_2(q) acting on P^1(F_q) and all
perfect matchings, and prints each G-orbit of matchings with its G^+-orbit
size and G^+-stabilizer order (G^+ = PSL_2(q), the elements of square
determinant).  For q = 5 it then checks, for every Klein four-subgroup V of
G^+ (the D_4 of the row):
  * V has three orbits of size two on P^1(F_5);
  * exactly one matching is V-invariant, namely the one pairing each orbit;
  * that matching has G^+-stabilizer of order 12 (A_4), so no matching has
    G^+-stabilizer exactly V;
  * N_G(V) has order 24 (S_4), contains elements outside G^+, and fixes that
    matching, so the G-orbit is not split.

Replay from the repository root:
    python3 notes/C1229/small_field_stabilizers.py
Expected last line: "C1229 small-field stabilizers: CHECK OK".
"""

import itertools


def group(q):
    points = list(range(q)) + ["inf"]
    index = {p: i for i, p in enumerate(points)}
    squares = {x * x % q for x in range(1, q)}

    def act(m, x):
        a, b, c, d = m
        if x == "inf":
            return "inf" if c == 0 else a * pow(c, -1, q) % q
        num, den = (a * x + b) % q, (c * x + d) % q
        return "inf" if den == 0 else num * pow(den, -1, q) % q

    elements, seen = [], set()
    for m in itertools.product(range(q), repeat=4):
        det = (m[0] * m[3] - m[1] * m[2]) % q
        if det == 0:
            continue
        perm = tuple(act(m, x) for x in points)
        if perm not in seen:
            seen.add(perm)
            elements.append((perm, det in squares))
    assert len(elements) == q * (q * q - 1)
    return points, index, elements


def matchings(seq):
    if not seq:
        yield ()
        return
    for i in range(1, len(seq)):
        for rest in matchings(seq[1:i] + seq[i + 1 :]):
            yield ((seq[0], seq[i]),) + rest


def main():
    for q in (5, 7):
        points, index, G = group(q)
        image = lambda perm, M: frozenset(
            frozenset(perm[index[x]] for x in e) for e in M
        )
        all_m = {frozenset(frozenset(e) for e in M) for M in matchings(points)}
        done = set()
        for M in sorted(all_m, key=lambda m: sorted(map(sorted, map(lambda e: [str(x) for x in e], m)))):
            if M in done:
                continue
            orbit_g = {image(p, M) for p, _ in G}
            orbit_p = {image(p, M) for p, plus in G if plus}
            done |= orbit_g
            stab = sum(1 for p, plus in G if plus and image(p, M) == M)
            print(
                f"q={q}: G-orbit {len(orbit_g)}, G+-orbit {len(orbit_p)}, "
                f"|Stab_G+| {stab}, split {len(orbit_p) < len(orbit_g)}"
            )
        if q != 5:
            continue
        identity = tuple(points)
        compose = lambda a, b: tuple(a[index[x]] for x in b)
        plus = [p for p, s in G if s]
        involutions = [p for p in plus if p != identity and compose(p, p) == identity]
        klein = {
            frozenset((identity, a, b, compose(a, b)))
            for a in involutions
            for b in involutions
            if a != b and compose(a, b) == compose(b, a)
        }
        assert len(klein) == 5
        for V in klein:
            orbits = {frozenset(v[index[x]] for v in V) for x in points}
            assert sorted(map(len, orbits)) == [2, 2, 2]
            invariant = [M for M in all_m if all(image(v, M) == M for v in V)]
            assert invariant == [frozenset(orbits)]
            M = invariant[0]
            assert sum(1 for p in plus if image(p, M) == M) == 12
            inverse = lambda p: tuple(sorted(points, key=lambda x: index[p[index[x]]]))
            normalizer = [
                (p, s)
                for p, s in G
                if {compose(compose(p, v), inverse(p)) for v in V} == set(V)
            ]
            assert len(normalizer) == 24
            assert any(not s for _, s in normalizer)
            assert all(image(p, M) == M for p, _ in normalizer)
        print("q=5: every Klein four-subgroup has one invariant matching, "
              "with G+-stabilizer A_4 and normalizer S_4 fixing it")
    print("C1229 small-field stabilizers: CHECK OK")


if __name__ == "__main__":
    main()
