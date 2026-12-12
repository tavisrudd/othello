"""Bounded-distance block decoder using Fano-plane local costs (adapted for C1444)."""
from __future__ import annotations

from itertools import combinations
import json
from random import Random


def lines_of(points):
    S = set(points)
    return tuple((x, y, x ^ y) for x, y in combinations(sorted(S), 2) if y < x ^ y and x ^ y in S)


def canon(v: int, L: tuple[int, int, int]) -> int:
    return min(v, *(v ^ x for x in L))


def extend_basis(gens, r: int) -> dict[int, int]:
    basis = []
    coords = {0: 0}
    for v in (*gens, *(1 << i for i in range(r))):
        if v in coords:
            continue
        bit = 1 << len(basis)
        basis.append(v)
        coords.update({x ^ v: a ^ bit for x, a in list(coords.items())})
    assert len(basis) == r
    return coords


def add_basis(b: list[int], v: int) -> None:
    while v:
        k = v.bit_length() - 1
        if not b[k]:
            b[k] = v
            return
        v ^= b[k]


def contains(b: list[int], v: int) -> bool:
    while v:
        k = v.bit_length() - 1
        if not b[k]:
            return False
        v ^= b[k]
    return True


def _xor(vals) -> int:
    out = 0
    for v in vals:
        out ^= v
    return out


class Geometry:
    def __init__(self, r: int):
        self.r = r
        self.N = 1 << r
        self.lines = lines_of(range(1, self.N))
        self.planes = {}
        for L in self.lines:
            ls = set(L)
            for z in range(1, self.N):
                if z in ls:
                    continue
                P = tuple(sorted(ls | {z} | {x ^ z for x in L}))
                if P not in self.planes:
                    self.planes[P] = lines_of(P)
        self.inc = {L: [] for L in self.lines}
        self.synd = {}
        self.values = {}
        self.m = 1 + 3 * (r - 3)
        for L in self.lines:
            self.values[L] = tuple(v for v in range(self.N) if canon(v, L) == v)
        for P, ls in self.planes.items():
            x, y = P[0], P[1]
            z = next(v for v in P if v not in (x, y, x ^ y))
            coords = extend_basis((x, y, z), r)
            for L in ls:
                self.inc[L].append(P)
                n = next(a for a in range(1, 8) if all((a & coords[v]).bit_count() % 2 == 0 for v in L))

                def syndrome(v: int) -> int:
                    c = coords[v]
                    s = (n & c).bit_count() % 2
                    for j in range(3, r):
                        if c >> j & 1:
                            s ^= n << (1 + 3 * (j - 3))
                    return s

                self.synd[P, L] = {v: syndrome(v) for v in self.values[L]}
        assert all(len(ps) == (1 << (r - 2)) - 1 for ps in self.inc.values())

    def encode(self, h: list[int], affine: int = 1):
        return {L: canon((L[0] & L[1] if affine else 0) ^ h[L[0]] ^ h[L[1]] ^ h[L[2]], L) for L in self.lines}

    def _patch_costs(self, P, L, w, target: int) -> dict[int, int]:
        ls = [M for M in self.planes[P] if M != L]
        base = target
        free = [0] * self.m
        known = []
        for M in ls:
            sm = self.synd[P, M]
            if w[M] is None:
                for v in sm.values():
                    add_basis(free, v)
            else:
                base ^= sm[w[M]]
                known.append(M)
        scores = {}
        residual = {a: base ^ self.synd[P, L][a] for a in self.values[L]}
        for k in range(len(known) + 1):
            for subset in combinations(known, k):
                b = free.copy()
                for M in subset:
                    for v in self.synd[P, M].values():
                        add_basis(b, v)
                for a, t in residual.items():
                    if a not in scores and contains(b, t):
                        scores[a] = k
                if len(scores) == len(residual):
                    return scores
        assert len(scores) == len(residual)
        return scores

    def decode_line(self, L, w, affine: int = 1):
        scores = {a: int(w[L] is not None and w[L] != a) for a in self.values[L]}
        for P in self.inc[L]:
            for a, c in self._patch_costs(P, L, w, affine).items():
                scores[a] += c
        m = min(scores.values())
        best = [a for a, s in scores.items() if s == m]
        return best, m

    def decode(self, w, affine: int = 1):
        out = {}
        for L in self.lines:
            bs, _ = self.decode_line(L, w, affine)
            if len(bs) != 1:
                raise ValueError(f"ambiguous line {L}")
            out[L] = bs[0]
        return out


def compute() -> dict:
    rng = Random(144)
    ranks = []
    total_decodes = 0
    for r in (3, 4, 5, 6):
        G = Geometry(r)
        dmin = (1 << (r - 1)) - 2
        count = 0
        for trial in range(8):
            target = trial % 2
            h = [rng.randrange(G.N) for _ in range(G.N)]
            d = G.encode(h, target)
            w = d.copy()
            assert all(target == _xor(G.synd[P, L][d[L]] for L in ls) for P, ls in G.planes.items())
            e = trial % (dmin // 2)
            s = dmin - 1 - 2 * e
            bad = rng.sample(list(G.lines), e + s)
            for L in bad[:e]:
                w[L] = rng.choice([a for a in G.values[L] if a != d[L]])
            for L in bad[e:]:
                w[L] = None
            query = G.lines if r <= 4 else tuple(dict.fromkeys((*bad, *rng.sample(list(G.lines), 12))))
            for L in query:
                bs, _ = G.decode_line(L, w, target)
                assert bs == [d[L]], (r, trial, L, bs, d[L])
                count += 1
        full_word_decoded = False
        if r == 5:
            d = G.encode([rng.randrange(G.N) for _ in range(G.N)], 1)
            w = d.copy()
            for L in rng.sample(list(G.lines), dmin // 2 - 1):
                w[L] = rng.choice([a for a in G.values[L] if a != d[L]])
            assert G.decode(w) == d
            count += len(G.lines)
            full_word_decoded = True

        zero = G.encode([0] * G.N, 0)
        h = [0] * G.N
        h[1] = 2
        u = G.encode(h, 0)
        support = [L for L in G.lines if u[L]]
        assert len(support) == dmin
        mid = zero.copy()
        for L in support[: dmin // 2]:
            mid[L] = u[L]
        L0 = support[0]
        best, min_score = G.decode_line(L0, mid, 0)
        assert 0 in best and u[L0] in best, (r, L0, best)
        total_decodes += count
        ranks.append({
            "rank": r,
            "d_min": dmin,
            "threshold_correct_line_decodes": count,
            "full_word_decode_verified": full_word_decoded,
            "midpoint_ambiguity_reproduced": True,
            "midpoint_best_candidates": sorted(best),
            "midpoint_score": min_score,
        })
    return {
        "schema": "c1444-decode-v1",
        "seed": 144,
        "total_threshold_correct_line_decodes": total_decodes,
        "ranks": ranks,
    }


if __name__ == "__main__":
    print(json.dumps(compute(), sort_keys=True, indent=2))
