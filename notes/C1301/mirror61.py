"""Verify the permanent half-turn reply on a reachable order-61 board."""

import argparse
import json
from pathlib import Path
import sys

from pairs import HERE, finite_seed, legal

Q = 61
PAIRS = ((4, 1262), (223, 1043), (1778, 3209), (1415, 3572), (310, 956))
RESULT = HERE / "mirror-61.json"


def data(native=None):
    root, pentad, fixed = finite_seed(Q)
    seed = (*pentad, fixed)
    cx, cy = ((v * pow(2, -1, Q)) % Q for v in (root + 2, 3 - root))

    def reflection(p):
        x, y = divmod(p, Q)
        return ((2 * cx - x) % Q) * Q + (2 * cy - y) % Q

    def blockers(menu):
        return sorted(p for p in menu if p // Q == cx or p % Q == cy)

    records = []
    for i in range(len(PAIRS) + 1):
        menu = legal(Q, seed)
        danger = blockers(menu)
        records.append(dict(size=len(seed) + 2, legal=len(menu), blockers=len(danger)))
        if native:
            grid, checked_menu, provider = native
            live, checked, _ = checked_menu(grid, seed, provider)
            assert checked == menu
        if i == len(PAIRS):
            break
        a, b = PAIRS[i]
        assert a in menu and reflection(a) == b and b in legal(Q, (*seed, a))
        if native:
            # Select the pair minimizing surviving blockers, then the least cell.
            flags = grid.line(Q, cx) | grid.line(0, cy)
            options = []
            for p in sorted(menu):
                r = reflection(p)
                if p >= r:
                    continue
                next_live = grid.play(seed, live, p)
                if (next_live >> r) & 1:
                    remaining = grid.play((*seed, p), next_live, r)
                    options.append(((remaining & flags).bit_count(), p, r))
            assert min(options)[1:] == (a, b)
        seed = (*seed, a, b)
    assert danger == [] and {reflection(p) for p in seed} == set(seed)
    assert len(menu) == 292
    for p in menu:
        assert reflection(p) != p and reflection(p) in legal(Q, (*seed, p))
    return dict(
        q=Q,
        center=[cx, cy],
        finite_six=[*pentad, fixed],
        pairs=PAIRS,
        positions=records,
        final_mirror_pairs=len(menu) // 2,
        winner_from_final=2,
    )


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--write", action="store_true")
    p.add_argument("--native-model", type=Path)
    p.add_argument("--native-provider", type=Path)
    args = p.parse_args()
    if bool(args.native_model) != bool(args.native_provider):
        p.error("supply both native arguments")
    native = None
    if args.native_model:
        sys.path.insert(0, str(args.native_model))
        from game import Grid, checked_menu
        from native import open_provider

        native = (Grid(Q), checked_menu, open_provider(args.native_provider))
    result = json.dumps(data(native), indent=2) + "\n"
    if args.write:
        RESULT.write_text(result)
    else:
        assert RESULT.read_text() == result
    print("Order 61: the 16-point arc has 292 legal moves in 146 legal mirror pairs.")


if __name__ == "__main__":
    main()
