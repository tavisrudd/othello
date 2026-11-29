"""Replay the opening witnesses with affine determinants and conic chords."""

from functools import cache
from itertools import combinations
import json
from pathlib import Path
import sys

import edge_transport_probe as base

sys.path.insert(0, str(base.ROOT / "rust/scripts"))
from a5_stab import act, mats


class Residual:
    def __init__(self, q, params):
        direct = base.REPLAY.Game(q)
        root = frozenset((t, pow(t, -1, q)) for t in params)
        self.points = sorted(direct.legal(root))
        self.bit = {p: 1 << i for i, p in enumerate(self.points)}
        self.full = (1 << len(self.points)) - 1
        self.pair = {
            b: sum(self.bit[r] for r in direct.legal(root | {p}))
            for p, b in self.bit.items()
        }
        self.lines = {
            self.bit[p] | self.bit[r]: sum(
                self.bit[t] for t in self.points if direct.collinear(p, r, t)
            )
            for p, r in combinations(self.points, 2)
        }

    @cache
    def legal(self, added):
        if not added:
            return self.full
        last = added & -added
        earlier = added ^ last
        moves = self.legal(earlier) & self.pair[last]
        while earlier:
            other = earlier & -earlier
            moves &= ~self.lines[last | other]
            earlier ^= other
        return moves

    def children(self, state):
        moves = self.legal(state)
        while moves:
            point = moves & -moves
            yield state | point
            moves ^= point

    @cache
    def boundary(self, state):
        moves = self.legal(state)
        return not moves or (
            moves.bit_count() == 2 and all(self.legal(t) for t in self.children(state))
        )

    @cache
    def obligations(self, state):
        return frozenset(
            t ^ state
            for t in self.children(state)
            if not any(self.boundary(u) for u in self.children(t))
        )

    def admits(self, x, r, depth):
        if not (self.legal(x) & r):
            return False
        target = x | r
        if depth == 0:
            return self.boundary(target)
        current = self.obligations(0)
        new = self.obligations(target)
        if x not in current or not new < current:
            return False
        if depth == 1:
            return not new
        assert depth == 2
        return all(
            any(not self.obligations(t) for t in self.children(target | p)) for p in new
        )


def check_orbits(record, game, params):
    q = record["q"]
    # Recover a plane point by the set of full-conic chords through it.
    chords = list(combinations(range(q + 1), 2))

    def incident(p, u, v):
        x, y = p
        return (u * y - 1 if v == q else x + u * v * y - u - v) % q == 0

    signatures = {
        p: frozenset((u, v) for u, v in chords if incident(p, u, v))
        for p in game.points
    }
    inverse = {sig: p for p, sig in signatures.items()}
    assert len(inverse) == len(signatures)
    group = []
    for matrix in mats(q):
        perm = tuple(act(matrix, t, q) for t in range(q + 1))
        if {perm[t] for t in params} == params:
            group.append(perm)
    depths = {tuple(row["opponent"]): row["deletions"] for row in record["moves"]}
    for name, test in record["symmetry"].items():
        action = [
            p
            for p in group
            if name == "six_set" or p[record["sixth"]] == record["sixth"]
        ]
        assert len(action) == test["group_order"]
        perms = []
        for f in action:
            perms.append(
                {
                    p: inverse[frozenset(tuple(sorted((f[u], f[v]))) for u, v in sig)]
                    for p, sig in signatures.items()
                }
            )
        unseen = set(game.points)
        for row in test["orbits"]:
            p = tuple(row["opponent"])
            orbit = {f[p] for f in perms}
            assert len(orbit) == row["size"] and orbit <= unseen
            unseen -= orbit
            assert all(depths[t] == row["depth"] for t in orbit)
            stab = [f for f in perms if f[p] == p]
            assert len(stab) == row["stabilizer"]
            x = game.bit[p]
            assert game.legal(x).bit_count() == row["legal"]
            fixed = [
                r
                for r, b in game.bit.items()
                if game.legal(x) & b and all(f[r] == r for f in stab)
            ]
            assert len(fixed) == row["fixed_legal"]
            got = row["fixed_witness"]
            if got is None:
                assert not any(game.admits(x, game.bit[r], depths[p]) for r in fixed)
            else:
                assert tuple(got) in fixed and game.admits(
                    x, game.bit[tuple(got)], depths[p]
                )
        assert not unseen


def verify(record):
    q = record["q"]
    ts = [*record["opening"], record["sixth"]]
    game = Residual(q, ts)
    assert len(game.obligations(0)) == record["root_defects"]
    opponents = [tuple(row["opponent"]) for row in record["moves"]]
    assert sorted(opponents) == game.points
    for row in record["moves"]:
        x = game.bit[tuple(row["opponent"])]
        depth = row["deletions"]
        assert game.admits(x, game.bit[tuple(row["reply"])], depth)
        if depth == 2:
            assert all(game.obligations(t) for t in game.children(x))
    check_orbits(record, game, set(ts) | {0, q})
    for method in (game.legal, game.boundary, game.obligations):
        method.cache_clear()


if __name__ == "__main__":
    data = json.loads(Path(__file__).with_name("opening-deletion.json").read_text())
    cases = data["openings"]
    assert [(r["q"], r["opening"], r["sixth"]) for r in cases] == [
        (11, [1, 3, 4], 7),
        (11, [1, 3, 4], 8),
        (17, [1, 2, 5], 14),
    ]
    for record in cases:
        verify(record)
        print("verified", record["q"], record["sixth"], len(record["moves"]))
    for record in data["pentad_geometry"]:
        q = record["q"]
        roots = {t for t in range(1, q) if pow(t, 5, q) == 1}
        assert roots == set(record["fifth_roots"])
        possible = set(range(1, q)) - roots
        legal = {
            (x, y)
            for x in possible
            for y in possible
            if all((x - t * t * y) % q for t in roots)
            and all((x + u * v * y - u - v) % q for u, v in combinations(roots, 2))
        }
        assert len(legal) == record["legal"]
        reps = {tuple(p) for p in record["representatives"]}
        for x, y in legal:
            orbit = {(a * x % q, pow(a, -1, q) * y % q) for a in roots}
            orbit |= {(v, u) for u, v in orbit}
            assert len(orbit) == 10 and orbit <= legal and min(orbit) in reps
        assert len(reps) * 10 == len(legal)
        print("verified pentad geometry", q, len(legal), len(reps))
