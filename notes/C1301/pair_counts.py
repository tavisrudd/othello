"""Count unordered two-move continuations by Burnside's lemma."""

import argparse
from itertools import combinations
import json
from pathlib import Path
import sys

from pairs import HERE, all_orbits, generated_group, legal

FIELDS = (11, 19, 29, 31, 41, 59, 61)
RESULT = HERE / "pair-counts.json"


def census(q, native=None):
    seed, groups = all_orbits(q)
    menu = sorted(legal(q, seed))
    points = [divmod(p, q) for p in menu]
    selected = [divmod(p, q) for p in seed]
    degree = []
    if native:
        grid, checked_menu, provider = native
        grid = grid(q)
    for group in groups:
        prefix = (*seed, group[0])
        next_menu = legal(q, prefix)
        if native:
            assert checked_menu(grid, prefix, provider)[1] == next_menu
        degree.append(len(next_menu))
    ordered = sum(len(g) * d for g, d in zip(groups, degree, strict=True))
    assert ordered % 2 == 0
    edges = ordered // 2

    def compatible(i, j):
        x, y = points[i]
        u, v = points[j]
        return (
            x != u
            and y != v
            and all(((u - x) * (b - y) - (v - y) * (a - x)) % q for a, b in selected)
        )

    index = {p: i for i, p in enumerate(menu)}
    actions = generated_group(q, menu)
    assert len(actions) == 60
    fixed_sum = edges
    for action in actions:
        fixed = [i for i, p in enumerate(action) if menu[i] == p]
        if len(fixed) == len(menu):
            continue
        fixed_sum += sum(compatible(i, j) for i, j in combinations(fixed, 2))
        for i, p in enumerate(action):
            j = index[p]
            if i < j and action[j] == menu[i]:
                fixed_sum += compatible(i, j)
    assert fixed_sum % 60 == 0
    return dict(
        q=q,
        sevenths=len(menu),
        seventh_orbits=len(groups),
        eighths_per_seventh=degree,
        unordered_pairs=edges,
        pair_orbits=fixed_sum // 60,
    )


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--write", action="store_true")
    p.add_argument(
        "--native-provider", type=Path, help="add a native menu replay at order 61"
    )
    p.add_argument(
        "--native-model", type=Path, help="directory with the native game adapter"
    )
    args = p.parse_args()
    native = None
    if bool(args.native_provider) != bool(args.native_model):
        p.error("supply both native arguments")
    if args.native_model:
        sys.path.insert(0, str(args.native_model))
        from game import Grid, checked_menu
        from native import open_provider

        native = (Grid, checked_menu, open_provider(args.native_provider))
    results = [census(q, native if q == 61 else None) for q in FIELDS]
    content = json.dumps(results, indent=2) + "\n"
    if args.write:
        RESULT.write_text(content)
    else:
        assert RESULT.read_text() == content
    for r in results:
        print(r["q"], r["unordered_pairs"], r["pair_orbits"])


if __name__ == "__main__":
    main()
