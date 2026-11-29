"""Generate and independently check the complete fixed-opponent q = 31 strategies."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
import zlib

HERE = Path(__file__).resolve().parent
Q = 31
ROOTS = [1, 2, 4, 8, 16]
DATA = HERE / "asymmetric-q31.json"
PROOF = HERE / "asymmetric-q31.proof.zlib"


def representatives(chart):
    points = [(t, pow(t, -1, Q)) if chart == "P0" else (t * t % Q, t) for t in ROOTS]

    def legal(x, y):
        return all(x != a and y != b for a, b in points) and all(
            ((x - a) * (v - b) - (y - b) * (u - a)) % Q
            for (a, b), (u, v) in combinations(points, 2)
        )

    for x in range(Q):
        for y in range(Q):
            if not legal(x, y):
                continue
            orbit = [
                (x * a % Q, y * pow(a, -1, Q) % Q)
                if chart == "P0"
                else (x * a * a % Q, y * a % Q)
                for a in ROOTS
            ]
            if (x, y) == min(orbit):
                yield chart, x, y


def generate(directory, jobs):
    solver = directory / "solve"
    subprocess.run(
        ["g++", "-std=c++20", "-O3", HERE / "pentad_deletion.cpp", "-o", solver],
        check=True,
    )

    def solve(key):
        chart, x, y = key
        path = directory / f"{chart}-{x}-{y}.bin"
        value, legal, nodes, cx, cy = subprocess.check_output(
            [solver, "--counter-proof", chart, str(x), str(y), path], text=True
        ).split()
        if value != "N":
            raise ValueError(
                f"expected a checked winning counter at {key}, got {value}"
            )
        return dict(
            chart=chart,
            reply=[x, y],
            counter=[int(cx), int(cy)],
            legal=int(legal),
            nodes=int(nodes),
            size=path.stat().st_size,
        )

    keys = [key for chart in ("P0", "E") for key in representatives(chart)]
    with ThreadPoolExecutor(max_workers=jobs) as pool:
        rows = list(pool.map(solve, keys))
    raw = b"".join(
        (directory / f"{r['chart']}-{r['reply'][0]}-{r['reply'][1]}.bin").read_bytes()
        for r in rows
    )
    return dict(
        schema="fixed-opponent-strategies.v1", sha256=sha256(raw).hexdigest(), rows=rows
    ), raw


def verify(directory, data, raw, jobs):
    if (
        data["schema"] != "fixed-opponent-strategies.v1"
        or sha256(raw).hexdigest() != data["sha256"]
    ):
        raise ValueError("incorrect strategy stream")
    checker = directory / "check"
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
    rows = data["rows"]
    expected = [key for chart in ("P0", "E") for key in representatives(chart)]
    if [(r["chart"], *r["reply"]) for r in rows] != expected:
        raise ValueError("incomplete orbit list")
    for chart, total in [("P0", 456), ("E", 451)]:
        points = [(x, y) for name, x, y in expected if name == chart]
        if (
            len(set(points)) != len(points)
            or (0, 0) not in points
            or 1 + 5 * (len(points) - 1) != total
        ):
            raise ValueError("incomplete opponent coverage")
    offset = 0
    for r in rows:
        size = r["size"]
        if not 0 <= size <= len(raw) - offset:
            raise ValueError("invalid strategy length")
        chart = r["chart"]
        x, y = r["reply"]
        (directory / f"{chart}-{x}-{y}.bin").write_bytes(raw[offset : offset + size])
        offset += size
    if offset != len(raw):
        raise ValueError("unconsumed strategy bytes")

    def check(r):
        x, y = r["reply"]
        chart = r["chart"]
        args = [
            chart,
            x,
            y,
            *r["counter"],
            r["legal"],
            r["nodes"],
            directory / f"{chart}-{x}-{y}.bin",
        ]
        subprocess.run([checker, "--asymmetric", *map(str, args)], check=True)

    with ThreadPoolExecutor(max_workers=jobs) as pool:
        list(pool.map(check, rows))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    for option in ("write", "check", "rebuild"):
        mode.add_argument("--" + option, action="store_true")
    parser.add_argument("--jobs", type=int, default=4)
    args = parser.parse_args()
    with TemporaryDirectory() as tmp:
        directory = Path(tmp)
        if args.check:
            data = json.loads(DATA.read_bytes())
            raw = zlib.decompress(PROOF.read_bytes())
        else:
            data, raw = generate(directory, args.jobs)
        verify(directory, data, raw, args.jobs)
        if args.write:
            DATA.write_text(json.dumps(data, separators=(",", ":")) + "\n")
            PROOF.write_bytes(zlib.compress(raw, 9))
        elif args.rebuild:
            if data != json.loads(DATA.read_bytes()) or raw != zlib.decompress(
                PROOF.read_bytes()
            ):
                raise ValueError("regenerated proof differs")
    print(f"checked all {len(data['rows'])} fixed-opponent reply orbits")


if __name__ == "__main__":
    main()
