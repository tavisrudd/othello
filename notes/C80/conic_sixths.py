"""Rebuild or verify the three sixth-point outcomes at the regular q = 31 pentad."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from itertools import combinations
import json
import lzma
from pathlib import Path
import subprocess

from pentad_transport import affine_image, audit, conic, legal_points
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
DATA = HERE / "conic-sixths.json"
PROOF = HERE / "conic-sixths.proof.xz"
Q = 31
PENTAD = {1, 2, 4, 8, 16}
# A matrix acts on the conic parameter by (a*t + b)/(c*t + d).
BRANCHES = (
    (3, 15, (1, 0, 0, 1)),
    (5, 29, (1, 28, 3, 27)),
    (15, 3, (1, 0, 0, 1)),
)
CHART = (1, -1, 1, -2)


def transform(matrix, t):
    a, b, c, d = matrix
    if (a * d - b * c) % Q == 0:
        raise ValueError("singular transport")
    n, den = (a, c) if t is None else (a * t + b, c * t + d)
    return n * pow(den, -1, Q) % Q if den % Q else None


def geometry():
    seven = PENTAD | {3, 15}
    covered = set()
    branches = []
    for t, answer, matrix in BRANCHES:
        source = PENTAD | {t, answer}
        assert len(source) == 7 and {transform(matrix, u) for u in source} == seven
        orbit = {a * s % Q for a in PENTAD for s in (t, pow(t, -1, Q))}
        assert not covered & orbit
        covered |= orbit
        branches.append(
            dict(sixth=t, answer=answer, transport=list(matrix), orbit=sorted(orbit))
        )
    assert covered == set(range(1, Q)) - PENTAD
    chart = {transform(CHART, t) for t in seven}
    assert {0, None} <= chart
    params = sorted(chart - {0, None})
    points = [(t, pow(t, -1, Q)) for t in params]

    def legal(x, y):
        return all(a != x and b != y for a, b in points) and all(
            ((x - a) * (v - b) - (y - b) * (u - a)) % Q
            for (a, b), (u, v) in combinations(points, 2)
        )

    moves = [(x, y) for x in range(Q) for y in range(Q) if legal(x, y)]
    homogeneous = legal_points(tuple(map(conic, seven)))
    assert {affine_image(CHART, p) for p in homogeneous} == set(moves)
    return branches, params, moves


def run(directory, jobs, *, rebuild=False, write=False, generated=None):
    branches, params, moves = geometry()
    transport_audit = audit((3, 15))
    checker = directory / "checker"
    subprocess.run(
        [
            "rustc",
            "--edition=2021",
            "-O",
            HERE / "pentad_proof_check.rs",
            "-o",
            checker,
        ],
        check=True,
    )

    def from_checker(*args):
        return subprocess.check_output([checker, *map(str, args)])

    menu = list(map(int, from_checker("--conic-menu", *params).split()))
    if menu != [Q * x + y for x, y in moves]:
        raise ValueError("affine and full-grid menus differ")

    if rebuild or write:
        if generated is None:
            solver = directory / "solver"
            subprocess.run(
                [
                    "g++",
                    "-std=c++20",
                    "-O3",
                    HERE / "pentad_deletion.cpp",
                    "-o",
                    solver,
                ],
                check=True,
            )

        def shard(move):
            x, y = move
            if generated is None:
                out = directory / f"{x}-{y}.bin"
                line = subprocess.check_output(
                    [solver, "--conic-counter", str(x), str(y), out, *map(str, params)],
                    text=True,
                )
            else:
                out = generated / f"{x}-{y}.bin"
                line = out.with_suffix(".txt").read_text()
            outcome, legal, nodes, cx, cy = line.split()
            if outcome != "N":
                raise ValueError(f"unanswered eighth point {move}")
            raw = out.read_bytes()
            return [x, y, int(cx), int(cy), int(legal), int(nodes), len(raw)], raw

        with ThreadPoolExecutor(max_workers=jobs) as pool:
            shards = list(pool.map(shard, moves))
        rows = [r for r, _ in shards]
        raw = b"".join(blob for _, blob in shards)
        del shards
        data = dict(
            schema="q31-conic-sixths.v1",
            branches=branches,
            chart=list(CHART),
            parameters=params,
            pentad_transport=transport_audit,
            sha256=sha256(raw).hexdigest(),
            rows=rows,
        )
    else:
        data = json.loads(DATA.read_bytes())
        raw = lzma.decompress(PROOF.read_bytes())

    if (
        data["schema"] != "q31-conic-sixths.v1"
        or data["branches"] != branches
        or data["chart"] != list(CHART)
        or data["parameters"] != params
        or data["pentad_transport"] != transport_audit
        or data["sha256"] != sha256(raw).hexdigest()
        or [tuple(row[:2]) for row in data["rows"]] != moves
    ):
        raise ValueError("incorrect strategy metadata")
    slices = []
    start = 0
    for *_, size in data["rows"]:
        if not 0 <= size <= len(raw) - start:
            raise ValueError("invalid proof length")
        slices.append((start, start + size))
        start += size
    if start != len(raw):
        raise ValueError("unconsumed proof stream")

    def verify(args):
        row, (first, last) = args
        x, y, cx, cy, legal, nodes, _ = row
        path = directory / f"verify-{x}-{y}.bin"
        path.write_bytes(raw[first:last])
        from_checker("--conic", *params, x, y, cx, cy, legal, nodes, path)
        path.unlink()

    with ThreadPoolExecutor(max_workers=jobs) as pool:
        list(pool.map(verify, zip(data["rows"], slices, strict=True)))

    if write:
        encoded = lzma.compress(raw, preset=6)
        PROOF.write_bytes(encoded)
        # One line per row keeps the large move table both compact and readable.
        header = dict(data)
        del header["rows"]
        prefix = json.dumps(header, indent=2).rstrip()[:-1].rstrip()
        DATA.write_text(
            prefix
            + ',\n  "rows": [\n    '
            + ",\n    ".join(map(json.dumps, data["rows"]))
            + "\n  ]\n}\n"
        )
    if write or rebuild:
        if (
            json.loads(DATA.read_bytes()) != data
            or lzma.decompress(PROOF.read_bytes()) != raw
        ):
            raise ValueError("regenerated certificate differs")
    print(
        f"verified {len(moves)} legal eighth moves and all three sixth-point transports"
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    for flag in ("check", "write", "rebuild"):
        mode.add_argument("--" + flag, action="store_true")
    parser.add_argument("--jobs", type=int, default=4)
    parser.add_argument(
        "--generated",
        type=Path,
        help="assemble existing native search shards for --write",
    )
    args = parser.parse_args()
    if args.generated is not None and not args.write:
        parser.error("--generated requires --write")
    with TemporaryDirectory() as tmp:
        run(
            Path(tmp),
            args.jobs,
            rebuild=args.rebuild,
            write=args.write,
            generated=args.generated,
        )


if __name__ == "__main__":
    main()
