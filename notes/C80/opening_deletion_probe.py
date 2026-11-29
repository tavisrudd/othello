"""Bound the required strict defect deletions at the two forced conic openings."""

import argparse
from collections import Counter
from functools import lru_cache
import json
from pathlib import Path

import edge_transport_probe as base

HERE = Path(__file__).resolve().parent
INPUT = HERE / "conic-entry.json"
OUTPUT = HERE / "opening-deletion.json"
geometry = base.load(
    base.ROOT / "rust/scripts/c80_spoiling_fibre_canonicalization.py",
    "opening_deletion_geometry",
)


def bits(mask):
    while mask:
        bit = mask & -mask
        yield bit
        mask ^= bit


class DeletionSearch:
    def __init__(self, legal):
        self.legal = legal

    @lru_cache(maxsize=65536)
    def small(self, state):
        moves = self.legal(state)
        if not moves:
            return True
        if moves.bit_count() != 2:
            return False
        one = moves & -moves
        return bool(self.legal(state | one) & (moves ^ one))

    @lru_cache(maxsize=65536)
    def direct(self, state, opponent):
        half = state | opponent
        return next((r for r in bits(self.legal(half)) if self.small(half | r)), 0)

    @lru_cache(maxsize=65536)
    def defects(self, state):
        return sum(x for x in bits(self.legal(state)) if not self.direct(state, x))

    @lru_cache(maxsize=65536)
    def accepts(self, state, budget):
        return all(self.reply(state, x, budget) for x in bits(self.defects(state)))

    @lru_cache(maxsize=65536)
    def reply(self, state, opponent, budget):
        immediate = self.direct(state, opponent)
        if immediate or budget == 0:
            return immediate
        half = state | opponent
        old = self.defects(state)
        for r in bits(self.legal(half)):
            target = half | r
            new = self.defects(target)
            if new != old and not (new & ~old) and self.accepts(target, budget - 1):
                return r
        return 0

    def admits(self, state, opponent, reply, budget):
        """Test a specified legal reply, including its hereditary continuation."""
        target = state | opponent | reply
        if self.direct(state, opponent):
            return self.small(target)
        if budget == 0:
            return False
        old, new = self.defects(state), self.defects(target)
        return new != old and not (new & ~old) and self.accepts(target, budget - 1)


def cell(q, bit):
    return list(divmod(bit.bit_length() - 1, q))


def openings():
    rows = {row["q"]: row for row in json.loads(INPUT.read_text())}
    for q, kind in ((11, "ordinary_only"), (17, "concurrent_only")):
        example = rows[q]["examples"][kind]
        for t, _ in example["winners"]:
            yield q, tuple(example["t3"]), t


def symmetry_test(game, search, root, sixth, rows):
    q = game.q
    points = [geometry.projective_point(game, i) for i in range(q * q)]
    selected = {points[b.bit_length() - 1] for b in bits(root)} | {game.a, game.b}
    full = [
        m
        for m in geometry.pgl2(q)
        if {geometry.sym2(q, m, p) for p in selected} == selected
    ]
    distinguished = points[game.conic_cell[sixth]]
    marked = [m for m in full if geometry.sym2(q, m, distinguished) == distinguished]
    depths = {x * q + y: row["deletions"] for row in rows for x, y in [row["opponent"]]}
    by_point = {points[i]: i for i in depths}
    tests = {}
    for name, group in (("six_set", full), ("sixth_marked", marked)):
        unseen = set(depths)
        orbits = []
        while unseen:
            index = min(unseen)
            opponent = 1 << index
            p = points[index]
            orbit = {by_point[geometry.sym2(q, m, p)] for m in group}
            assert orbit <= unseen and all(depths[i] == depths[index] for i in orbit)
            unseen -= orbit
            stabilizer = [m for m in group if geometry.sym2(q, m, p) == p]
            fixed = [
                r
                for r in bits(game.legal_mask(root | opponent))
                if all(
                    geometry.sym2(q, m, points[r.bit_length() - 1])
                    == points[r.bit_length() - 1]
                    for m in stabilizer
                )
            ]
            depth = depths[index]
            witness = next(
                (
                    r
                    for r in fixed
                    if depth is not None and search.admits(root, opponent, r, depth)
                ),
                0,
            )
            orbits.append(
                {
                    "opponent": cell(q, opponent),
                    "size": len(orbit),
                    "depth": depth,
                    "stabilizer": len(stabilizer),
                    "legal": game.legal_mask(root | opponent).bit_count(),
                    "fixed_legal": len(fixed),
                    "fixed_witness": cell(q, witness) if witness else None,
                }
            )
        tests[name] = {"group_order": len(group), "orbits": orbits}
    return tests


def classify(q, triple, sixth, game):
    root = sum(1 << game.conic_cell[t] for t in (*triple, sixth))
    search = DeletionSearch(game.legal_mask)
    old = search.defects(root)
    rows = []
    for x in bits(game.legal_mask(root)):
        for budget in range(old.bit_count() + 1):
            r = search.reply(root, x, budget)
            if r:
                rows.append(
                    {"opponent": cell(q, x), "reply": cell(q, r), "deletions": budget}
                )
                break
        else:
            rows.append({"opponent": cell(q, x), "reply": None, "deletions": None})
    return {
        "q": q,
        "opening": list(triple),
        "sixth": sixth,
        "root_defects": old.bit_count(),
        "moves": rows,
        "symmetry": symmetry_test(game, search, root, sixth, rows),
    }


def pentad_geometry(q):
    roots = [t for t in range(1, q) if pow(t, 5, q) == 1]
    assert len(roots) == 5
    selected = frozenset({(0, 0)} | {(t, pow(t, -1, q)) for t in roots})
    game = base.REPLAY.Game(q)
    legal = game.legal(selected)
    unseen = set(legal)
    representatives = []
    while unseen:
        x, y = min(unseen)
        representatives.append([x, y])
        orbit = {
            (a * u % q, pow(a, -1, q) * v % q)
            for a in roots
            for u, v in ((x, y), (y, x))
        }
        assert len(orbit) == 10 and orbit <= unseen
        unseen -= orbit
    return {
        "q": q,
        "fifth_roots": roots,
        "legal": len(legal),
        "representatives": representatives,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--write", action="store_true")
    mode.add_argument("--check", action="store_true")
    args = parser.parse_args()
    rows = []
    games = {}
    for q, triple, sixth in openings():
        if q not in games:
            games[q] = base.SOURCE.KERNEL.C20.PrimeGridGame(q)
        row = classify(q, triple, sixth, games[q])
        rows.append(row)
        print(
            q,
            sixth,
            row["root_defects"],
            Counter(r["deletions"] for r in row["moves"]),
            flush=True,
        )
    data = {"openings": rows, "pentad_geometry": [pentad_geometry(q) for q in (11, 31)]}
    contents = json.dumps(data, sort_keys=True, indent=1) + "\n"
    if args.write:
        OUTPUT.write_text(contents)
    elif contents != OUTPUT.read_text():
        raise SystemExit("opening-deletion certificate differs")


if __name__ == "__main__":
    main()
