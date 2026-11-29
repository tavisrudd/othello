"""Generate deadline strategies on unordered pairs, or independently replay them."""

import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from functools import partial
from hashlib import sha256
import json
import lzma
from pathlib import Path
import struct
import subprocess

from pairs import HERE, partition
from repair import repair_row
from upper import run_row

HEADER = struct.Struct("<HHhH")
OLD_HEADER = struct.Struct("<HHHHH")
PROOF = HERE / "pairs-31.proof.xz"
SUMMARY = HERE / "pairs-31.json"


def old_rows():
    source = HERE.parent / "C1299"
    raw = lzma.decompress((source / "sevenths-q31.proof.xz").read_bytes())
    assert (
        sha256(raw).hexdigest()
        == json.loads((source / "sevenths-q31.json").read_text())["raw_sha256"]
    )
    offset = 0
    result = {}
    while offset < len(raw):
        a, b, ninth, _, size = OLD_HEADER.unpack_from(raw, offset)
        offset += OLD_HEADER.size
        choices = struct.unpack_from(f"<{size}H", raw, offset)
        offset += 2 * size
        assert (a, b) not in result
        result[a, b] = (ninth, choices)
    assert offset == len(raw)
    return result


def unpack_signed(path):
    return [v for (v,) in struct.iter_unpack("<h", path.read_bytes())]


def build_row(work, binary, seed, old, item):
    i, (a, b) = item
    ninth, original = old[a, b]
    prefix = (*seed, a, b, ninth)
    path = run_row(binary, 31, 17, work / "rows", (i, (prefix, original)))
    choices = unpack_signed(path)
    if -1 in choices:
        repair_row(work / "repairs", binary, 31, 17, (i, prefix))
        ninth, *choices = unpack_signed(work / "repairs" / f"{i}.bin")
    return HEADER.pack(a, b, ninth, len(choices)) + struct.pack(
        f"<{len(choices)}H", *choices
    )


def chunks(raw, pairs):
    offset = 0
    for expected in pairs:
        a, b, ninth, size = HEADER.unpack_from(raw, offset)
        assert (a, b) == expected and (ninth >= 0 or (ninth == -1 and size == 0))
        offset += HEADER.size
        choices = struct.unpack_from(f"<{size}H", raw, offset)
        offset += 2 * size
        yield expected, ninth, choices
    assert offset == len(raw)


def line(prefix, choices=None):
    base = " ".join(map(str, prefix))
    return base if choices is None else base + " | " + " ".join(map(str, choices))


def replay(binary, jobs, deadline, lines):
    def check(batch):
        subprocess.run(
            [binary, "31", str(deadline)],
            input="\n".join(batch) + "\n",
            text=True,
            check=True,
        )

    with ThreadPoolExecutor(jobs) as pool:
        list(pool.map(check, (lines[i : i + 8] for i in range(0, len(lines), 8))))


def verify(binary, jobs, raw, geometry):
    seed, groups, reps, degree, pairs = geometry
    upper = []
    misses = Counter()
    boundaries = 0
    for (a, b), ninth, choices in chunks(raw, pairs):
        prefix = (*seed, a, b)
        if ninth == -1:
            upper.append(line(prefix))
            for p in (a, b):
                misses[reps[p]] += pairs[a, b]
        else:
            upper.append(line((*prefix, ninth), choices))
            boundaries += len(choices)
    replay(binary, jobs, 17, upper)
    delay = json.loads((HERE.parent / "C1300/lower-31.json").read_text())["roots"]
    (root,) = (r for r in delay if tuple(r["seed"]) == seed)
    assert [(a, w) for a, w, _ in root["rows"]] == [(g[0], len(g)) for g in groups]
    replay(binary, jobs, 15, [line((*seed, a, b)) for a, _, b in root["rows"]])
    profile = []
    for group in groups:
        a = group[0]
        assert misses[a] % len(group) == 0
        profile.append(
            dict(
                seventh=a,
                weight=len(group),
                legal_eighths=degree[a],
                eighths_denying_17=misses[a] // len(group),
            )
        )
    return dict(
        q=31,
        seed=seed,
        pair_orbits=len(pairs),
        unordered_pairs=sum(pairs.values()),
        orbit_lengths=dict(sorted(Counter(pairs.values()).items())),
        checked_elevenths=boundaries,
        sevenths_forcing_17=sum(len(g) for g in groups if not misses[g[0]]),
        seventh_orbits=profile,
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("replay", type=Path)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--write", action="store_true")
    mode.add_argument("--rebuild", action="store_true")
    parser.add_argument("--search", type=Path)
    parser.add_argument("--work", type=Path)
    parser.add_argument("--jobs", type=int, default=8)
    args = parser.parse_args()
    if args.jobs < 1 or (
        (args.write or args.rebuild) and not (args.work and args.search)
    ):
        parser.error(
            "generation needs --work and --search, and --jobs must be positive"
        )
    geometry = partition()
    seed, _, _, _, pairs = geometry
    print(
        f"{len(pairs)} pair orbits on {sum(pairs.values())} unordered pairs", flush=True
    )
    if args.write or args.rebuild:
        for folder in ("rows", "repairs"):
            (args.work / folder).mkdir(exist_ok=True, parents=True)
        worker = partial(build_row, args.work, args.search, seed, old_rows())
        with ThreadPoolExecutor(args.jobs) as pool:
            raw = b"".join(pool.map(worker, enumerate(pairs)))
    else:
        raw = lzma.decompress(PROOF.read_bytes())
    result = json.dumps(verify(args.replay, args.jobs, raw, geometry), indent=2) + "\n"
    if args.write:
        PROOF.write_bytes(lzma.compress(raw))
        SUMMARY.write_text(result)
    else:
        assert SUMMARY.read_text() == result
        if args.rebuild:
            assert raw == lzma.decompress(PROOF.read_bytes())
    print(result, end="")


if __name__ == "__main__":
    main()
