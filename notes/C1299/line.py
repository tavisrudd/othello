"""Replay one common coordinate line and the two smaller prime-field controls."""

import argparse
import json
from pathlib import Path
import struct
import subprocess
from tempfile import TemporaryDirectory

from orbits import all_orbits, finite_seed, legal
from sevenths import PROOF, HEADER
import lzma

HERE = Path(__file__).resolve().parent
PATH = (
    (0, 4),
    (17, 23),
    (12, 7),
    (-2, 0),
    (4, 6),
    (-8, -13),
    (-13, -9),
    (19, -12),
    (8, -2),
    (22, 11),
)
EXTRA = (-5, 3)


def encode(q, point):
    x, y = point
    return (x % q) * q + y % q


def tail_value(binary, q, seed):
    s = " ".join(map(str, seed)) + "\n"
    result = subprocess.check_output([binary, str(q)], input=s, text=True)
    value, menu, finish = result.split()
    assert int(menu) == len(legal(q, seed))
    return value, int(finish)


def certified_prefixes():
    source = json.loads((HERE.parent / "C1297/fixed-six.json").read_bytes())
    a, b, _ = [encode(29, p) for p in PATH[:3]]
    row = next(r for r in source["rows"] if r["seventh"] == a)
    assert row["eighth"] == b
    raw = lzma.decompress(PROOF.read_bytes())
    offset = 0
    a, b, c = [encode(31, p) for p in PATH[:3]]
    while offset < len(raw):
        first, second, third, _ = HEADER.unpack_from(raw, offset)
        offset += HEADER.size
        (n,) = struct.unpack_from("<H", raw, offset)
        offset += 2 + 2 * n
        if (first, second) == (a, b):
            assert third == c
            return
    raise ValueError("missing winning ninth for the paired line")


def check_line(binary, q):
    _, B, E = finite_seed(q)
    seed = (*B, E)
    history = []
    for k in range(6, 17):
        menu = legal(q, seed)
        if (q == 29 and k >= 10) or (q == 31 and k >= 11):
            outcome, finish = tail_value(binary, q, seed)
        else:
            # At 29 the fixed six and recorded eight are P. At 31 the
            # independently verified seven and its recorded ninth are P.
            # Every legal child of either P-position is therefore N.
            outcome = "P" if (k % 2 == 0) == (q == 29) else "N"
            finish = None
        assert (outcome == "P") == ((k % 2 == 0) == (q == 29))
        item = dict(selected=k, legal=len(menu), value=outcome)
        if finish is not None:
            item["optimal_tail_finish"] = finish
        history.append(item)
        if k < 16:
            p = encode(q, PATH[k - 6])
            assert p in menu
            seed += (p,)
    final = legal(q, seed)
    if q == 29:
        assert not final
    else:
        assert final == {encode(q, EXTRA)} and not legal(q, (*seed, encode(q, EXTRA)))
    a, b, p = (1, 1), PATH[2], EXTRA
    det = (a[0] - p[0]) * (b[1] - p[1]) - (b[0] - p[0]) * (a[1] - p[1])
    assert det == 58 and ((det % q == 0) == (q == 29))
    return history


def controls(binary, q):
    seed, groups = all_orbits(q)
    rows = []
    for g in groups:
        values = {tail_value(binary, q, (*seed, a)) for a in g}
        ((value, finish),) = values
        assert value == "N"
        rows.append(
            dict(
                representative=divmod(g[0], q),
                orbit=len(g),
                seven_value=value,
                finish=finish,
            )
        )
    return rows


def previous_coverage():
    # Work in the earlier multiplicative conic chart. Use all projectivities
    # sending an ordered frame of a certified seven to the marked six.
    import sys

    sys.path.insert(0, str(HERE.parent / "C80"))
    from mixed_sevens import PENTAD, PLANE, frames
    from pentad_transport import frame_coordinates

    six = (*PENTAD, (0, 0, 1))
    f = frame_coordinates(six[:4])
    rest = {f(p) for p in six[4:]}
    inverse = {f(p): p for p in PLANE}
    old = json.loads((HERE.parent / "C80/unrestricted-q31.json").read_bytes())
    covered = {}
    all_moves = set()
    for i, target in enumerate(old["targets"]):
        seven = (*PENTAD, tuple(target["sixth"]), tuple(target["seventh"]))
        moves = set()
        for _, images in frames(seven):
            if rest <= set(images):
                (p,) = set(images) - rest
                moves.add(inverse[p])
        if moves:
            assert not all_moves.intersection(moves)
            all_moves.update(moves)
            covered[i] = len(moves)
    assert sorted(covered.values()) == [12, 20]
    return covered


def seven_stabilizers(q):
    from rational import stabilizer

    seed, groups = all_orbits(q)
    points = ((1, 0, 0), (0, 1, 0), *((*divmod(p, q), 1) for p in seed))
    sizes = [stabilizer(q, (*points, (*divmod(group[0], q), 1))) for group in groups]
    # Count every symmetry of the unmarked seven, allowing the seventh to move.
    assert all(n * len(group) == 60 for n, group in zip(sizes, groups, strict=True))
    return sizes


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--write", action="store_true")
    args = parser.parse_args()
    certified_prefixes()
    with TemporaryDirectory() as temp:
        binary = Path(temp) / "deadline"
        subprocess.run(
            [
                "rustc",
                "--edition=2021",
                "-O",
                "-Ctarget-cpu=native",
                HERE / "deadline.rs",
                "-o",
                binary,
            ],
            check=True,
        )
        result = dict(
            previous_q31_targets=previous_coverage(),
            full_seven_stabilizers={q: seven_stabilizers(q) for q in (11, 19, 29, 31)},
            common_moves=PATH,
            extra_at_31=EXTRA,
            matched_line={q: check_line(binary, q) for q in (29, 31)},
            small_controls={q: controls(binary, q) for q in (11, 19)},
        )
    data = json.dumps(result, indent=2) + "\n"
    path = HERE / "line.json"
    if args.write:
        path.write_text(data)
    else:
        assert data == path.read_text()
    print("Paired optimal-play line and all 152 small-field seventh moves verified.")


if __name__ == "__main__":
    main()
