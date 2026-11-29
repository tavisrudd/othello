"""Regenerate or independently verify the q=31 order-five outcome certificate."""

import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
import zlib

HERE = Path(__file__).resolve().parent
DATA = HERE / "pentad-q31.json"
PROOF = HERE / "pentad-q31.proof.zlib"
OPENINGS = HERE / "opening-deletion.json"


def digest(data):
    return hashlib.sha256(data).hexdigest()


def representatives():
    (row,) = (
        r for r in json.loads(OPENINGS.read_bytes())["pentad_geometry"] if r["q"] == 31
    )
    return row["representatives"]


def generate(directory, jobs):
    binary = directory / "search"
    subprocess.run(
        ["g++", "-std=c++20", "-O3", HERE / "pentad_deletion.cpp", "-o", binary],
        check=True,
    )

    def task(opponent):
        x, y = opponent
        path = directory / f"{x}-{y}.proof"
        result = subprocess.check_output([binary, str(x), str(y), path], text=True)
        ox, oy, replies, defects, rx, ry, nodes = map(int, result.split())
        assert (ox, oy) == (x, y)
        return {
            "opponent": opponent,
            "reply": None if rx < 0 else [rx, ry],
            "legal_replies": replies,
            "root_defects": defects,
            "proved_positions": nodes,
            "bytes": path.stat().st_size,
        }

    with ThreadPoolExecutor(max_workers=jobs) as pool:
        rows = list(pool.map(task, representatives()))
    stream = b"".join(
        (directory / f"{x}-{y}.proof").read_bytes()
        for x, y in (row["opponent"] for row in rows)
    )
    data = {
        "schema": "pentad-response-proof-v1",
        "q": 31,
        "root_legal": 320,
        "representatives_source_sha256": digest(OPENINGS.read_bytes()),
        "uncompressed_sha256": digest(stream),
        "orbits": rows,
    }
    return data, stream


def verify(directory, data, stream):
    if (
        data["schema"] != "pentad-response-proof-v1"
        or data["q"] != 31
        or data["root_legal"] != 320
    ):
        raise ValueError("unexpected certificate header")
    if data["representatives_source_sha256"] != digest(OPENINGS.read_bytes()):
        raise ValueError("opening geometry changed")
    if digest(stream) != data["uncompressed_sha256"]:
        raise ValueError("incorrect strategy stream")
    rows = data["orbits"]
    if [row["opponent"] for row in rows] != representatives():
        raise ValueError("opponent orbit list differs")
    offset = 0
    header = []
    for row in rows:
        x, y = row["opponent"]
        rx, ry = row["reply"] or (-1, -1)
        end = offset + row["bytes"]
        if not offset <= end <= len(stream):
            raise ValueError("invalid strategy section")
        (directory / f"{x}-{y}.proof").write_bytes(stream[offset:end])
        offset = end
        header.append(
            f"{x} {y} {row['legal_replies']} {row['root_defects']} {rx} {ry} {row['proved_positions']}"
        )
    if offset != len(stream):
        raise ValueError("trailing strategy bytes")
    (directory / "rows").write_text("\n".join(header) + "\n")
    checker = directory / "verify"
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
    subprocess.run([checker, directory], check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument(
        "--check",
        action="store_true",
        help="verify the tracked proof without searching",
    )
    group.add_argument(
        "--write", action="store_true", help="search and verify before writing"
    )
    group.add_argument(
        "--rebuild",
        action="store_true",
        help="repeat search and compare both artifacts",
    )
    parser.add_argument("--jobs", type=int, default=4)
    args = parser.parse_args()
    with TemporaryDirectory() as tmp:
        directory = Path(tmp)
        if args.check:
            verify(
                directory,
                json.loads(DATA.read_bytes()),
                zlib.decompress(PROOF.read_bytes()),
            )
            return
        data, stream = generate(directory, args.jobs)
        verify(directory, data, stream)
        contents = json.dumps(data, indent=2) + "\n"
        if args.write:
            DATA.write_text(contents)
            PROOF.write_bytes(zlib.compress(stream, 9))
        elif (
            DATA.read_text() != contents
            or zlib.decompress(PROOF.read_bytes()) != stream
        ):
            raise SystemExit("regenerated certificate differs")


if __name__ == "__main__":
    main()
