"""Check or reproduce the regular-pentad strategy in the plane of order 31."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from itertools import combinations
import json
import lzma
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

from mixed_sevens import PENTAD, PLANE, fifths_from_targets, geometry
from pentad_transport import cross, dot, legal_points

HERE = Path(__file__).resolve().parent
RECORD = HERE / "unrestricted-q31.json"
PROOF = HERE / "unrestricted-q31.proof.xz"
SCHEMA = "regular-pentad-strategy.v1"


def routes(targets):
    point_id = {p: i for i, p in enumerate(PLANE)}
    replies = {}
    for index, (_, pairs, _) in enumerate(targets):
        for a, b in pairs:
            for x, y in ((a, b), (b, a)):
                replies.setdefault(x, (y, index))
    if set(replies) != legal_points(PENTAD):
        raise ValueError("winning sevenths do not cover the entire sixth menu")
    table = []
    for x, (y, index) in sorted(replies.items(), key=lambda item: point_id[item[0]]):
        if not all(dot(cross(a, b), y) for a, b in combinations((*PENTAD, x), 2)):
            raise ValueError("transported seventh is illegal")
        table.append([point_id[x], point_id[y], index])
    return table


def assemble(seeds, solve, jobs):
    """Use only the chosen seventh-point targets as search inputs."""
    targets = [geometry(a, b) for a, b in seeds]
    sixths = routes(targets)
    table = []
    stream = bytearray()
    with ThreadPoolExecutor(max_workers=jobs) as pool:
        for i, ((a, b), (cells, _, orbits)) in enumerate(
            zip(seeds, targets, strict=True)
        ):
            rows = []
            work = [(i, cells, x) for x in orbits]
            for x, (ninth, legal, proof) in zip(
                orbits, pool.map(solve, work), strict=True
            ):
                if ninth < 0 or len(proof) % 2:
                    raise ValueError(
                        f"missing counter or incomplete word at target {i}, move {x}"
                    )
                rows.append([x, ninth, legal, len(proof) // 2])
                stream.extend(proof)
            table.append(
                dict(
                    sixth=a,
                    seventh=b,
                    cells=cells,
                    legal_eighths=sum(map(len, orbits.values())),
                    rows=rows,
                )
            )
    data = dict(
        schema=SCHEMA,
        sha256=sha256(stream).hexdigest(),
        targets=table,
        sixths=sixths,
        frame=fifths_from_targets(seeds),
    )
    return data, bytes(stream)


def rebuild(seeds, folder, jobs):
    solver = folder / "solver"
    subprocess.run(
        ["g++", "-std=c++20", "-O3", HERE / "pentad_deletion.cpp", "-o", solver],
        check=True,
    )

    def search(task):
        i, cells, a = task
        out = folder / f"rebuilt-{i}-{a}"
        x, y = divmod(a, 31)
        reply = subprocess.check_output(
            [solver, "--mixed-strategy", str(x), str(y), out, *map(str, cells)]
        )
        b, legal = map(int, reply.split())
        return b, legal, out.read_bytes()

    return assemble(seeds, search, jobs)


def check(jobs, regenerate=False):
    data = json.loads(RECORD.read_bytes())
    proof = lzma.decompress(PROOF.read_bytes())
    if data["schema"] != SCHEMA or sha256(proof).hexdigest() != data["sha256"]:
        raise ValueError("incorrect proof digest or schema")
    seeds = [(t["sixth"], t["seventh"]) for t in data["targets"]]
    targets = [geometry(a, b) for a, b in seeds]
    if data["frame"] != fifths_from_targets(seeds):
        raise ValueError("incorrect fifth-move coverage")
    if data["sixths"] != routes(targets):
        raise ValueError("incorrect sixth-point strategy")
    with TemporaryDirectory() as tmp:
        folder = Path(tmp)
        if regenerate and rebuild(seeds, folder, jobs) != (data, proof):
            raise ValueError("regenerated strategy differs")
        checker = folder / "checker"
        subprocess.run(
            [
                "rustc",
                "--edition=2021",
                "-O",
                "-Ctarget-cpu=native",
                HERE / "pentad_proof_check.rs",
                "-o",
                checker,
            ],
            check=True,
        )
        start = 0
        batches = []
        for i, (target, (cells, _, orbits)) in enumerate(
            zip(data["targets"], targets, strict=True)
        ):
            if target["cells"] != cells or target["legal_eighths"] != sum(
                map(len, orbits.values())
            ):
                raise ValueError("incorrect affine chart or eighth count")
            args = list(map(str, cells))
            menu = subprocess.check_output([checker, "--mixed-menu", *args])
            if sorted(x for orbit in orbits.values() for x in orbit) != list(
                map(int, menu.split())
            ):
                raise ValueError("homogeneous and affine eighth menus disagree")
            if [row[0] for row in target["rows"]] != list(orbits):
                raise ValueError("missing or repeated eighth orbit")
            lines = []
            for a, b, legal, tenths in target["rows"]:
                stop = start + 2 * tenths
                if not start <= stop <= len(proof):
                    raise ValueError("invalid strategy length")
                path = folder / f"{i}-{a}.proof"
                path.write_bytes(proof[start:stop])
                start = stop
                lines.append(f"{a} {b} {legal} {path}\n")
            for first in range(0, len(lines), 24):
                batch = folder / f"{i}-{first}.txt"
                batch.write_text("".join(lines[first : first + 24]))
                batches.append([checker, "--compact-batch", *args, batch])
        if start != len(proof):
            raise ValueError("unused proof bytes")
        with ThreadPoolExecutor(max_workers=jobs) as pool:
            list(pool.map(lambda cmd: subprocess.run(cmd, check=True), batches))
    print(
        f"verified {len(data['sixths'])} sixth moves, {len(targets)} seven-point targets, "
        f"{sum(len(t['rows']) for t in data['targets'])} eighth orbits and "
        f"{len(proof) // 2} eleven-point continuations"
    )
    return data


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--rebuild", action="store_true")
    parser.add_argument("--jobs", type=int, default=4)
    args = parser.parse_args()
    check(args.jobs, args.rebuild)
