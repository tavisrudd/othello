"""Replay a common sequence preserving optimal finish times in both fields."""

import argparse
import json
import lzma
from pathlib import Path
import struct
import subprocess

from openings import HERE, finite_seed, frames, legal

MOVES = (
    (0, 7),
    (-6, 8),
    (3, -27),
    (-3, -2),
    (-13, -5),
    (10, -7),
    (20, -14),
    (15, -20),
    (-36, 3),
    (9, -29),
)
EXTRA = (6, -12)


def finite(q, point):
    x, y = point
    return (x % q) * q + y % q


def line(seed):
    return " ".join(map(str, seed))


def check(q, search, replay, tail, write):
    limit = 16 if q == 29 else 17
    _, pentad, e = finite_seed(q)
    seed = (*pentad, e)
    prefixes = [seed]
    for xy in MOVES:
        point = finite(q, xy)
        assert point in legal(q, seed)
        seed = (*seed, point)
        prefixes.append(seed)
    menus = [legal(q, s) for s in prefixes]

    # At 29 the certified eighth gives a fast win after the chosen seventh.
    # At 31 the chosen seventh is one of the global upper strategy's targets.
    if q == 29:
        source = json.loads((HERE.parent / "C1297/fixed-six.json").read_bytes())
        (row,) = [r for r in source["rows"] if r["seventh"] == prefixes[1][-1]]
        assert row["eighth"] == prefixes[2][-1]
    else:
        target = json.loads((HERE.parent / "C80/unrestricted-q31.json").read_bytes())[
            "targets"
        ][2]
        _, rest = next(frames(q, tuple(target["cells"])))
        assert any(other == rest for _, other in frames(q, prefixes[1]))
        nine = prefixes[3]
        proof = HERE / "matched-nine.proof.xz"
        if write:
            choices = list(
                map(
                    int,
                    subprocess.check_output(
                        [search, "cover", "31", "17", *map(str, nine)], text=True
                    ).split(),
                )
            )
            assert len(choices) == len(menus[3]) and min(choices) >= 0
            raw = struct.pack(f"<{len(choices)}H", *choices)
        else:
            raw = lzma.decompress(proof.read_bytes())
            choices = struct.unpack(f"<{len(menus[3])}H", raw)
        subprocess.run(
            [replay, "31", "17"],
            input=line(nine) + " | " + line(choices) + "\n",
            text=True,
            check=True,
        )
        if write:
            proof.write_bytes(lzma.compress(raw))

    # The remaining early lower bounds follow across a move by the player
    # seeking the deadline. Directly check each chosen move by the delayer.
    tests = (7, 9) if q == 29 else (8, 10)
    data = "".join(line(prefixes[k - 6]) + "\n" for k in tests)
    subprocess.run([replay, str(q), str(limit - 2)], input=data, text=True, check=True)
    start = 10 if q == 29 else 11
    data = "".join(line(s) + "\n" for s in prefixes[start - 6 :])
    replies = subprocess.check_output(
        [tail, str(q)], input=data, text=True
    ).splitlines()
    for k, output in zip(range(start, 17), replies, strict=True):
        outcome, menu, finish = output.split()
        assert outcome == ("P" if k % 2 == limit % 2 else "N")
        assert int(finish) == limit and int(menu) == len(menus[k - 6])
    last = menus[-1]
    if q == 31:
        assert finite(q, EXTRA) in last and len(last) == 4
        assert all(not legal(q, (*seed, p)) for p in last)
    else:
        assert not last
    return dict(
        legal_counts=list(map(len, menus)),
        final_moves=sorted(divmod(p, q) for p in last),
        optimal_finish=limit,
    )


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("search", type=Path)
    p.add_argument("replay", type=Path)
    p.add_argument("tail", type=Path)
    p.add_argument("--write", action="store_true")
    args = p.parse_args()
    result = dict(
        common_moves=MOVES,
        last_at_31=EXTRA,
        fields={
            q: check(q, args.search, args.replay, args.tail, args.write)
            for q in (29, 31)
        },
    )
    path = HERE / "matched.json"
    text = json.dumps(result, indent=2) + "\n"
    if args.write:
        path.write_text(text)
    else:
        assert path.read_text() == text
    print(
        "The matched prefixes preserve both optimal finish times. At move 16 the legal menus have sizes zero and four."
    )


if __name__ == "__main__":
    main()
