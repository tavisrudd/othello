"""Locate the regular fixed sixth in both deadline proofs."""

import argparse
import json
from pathlib import Path
import struct
import lzma
import subprocess
from openings import HERE, finite_seed, orbits


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("search", type=Path)
    p.add_argument("replay", type=Path)
    p.add_argument("--write", action="store_true")
    args = p.parse_args()
    q = 29
    _, pentad, fixed = finite_seed(q)
    seed = (*pentad, fixed)
    lower = json.loads((HERE / "lower-29.json").read_bytes())["roots"]
    assert len(lower) == 1 and tuple(lower[0]["seed"]) == pentad
    (delay,) = ([a, w, r] for a, w, r in lower[0]["rows"] if a == fixed)
    assert delay[1] == 1
    old = json.loads((HERE.parent / "C1297/fixed-six.json").read_bytes())
    groups = orbits(q, seed)
    assert [r["seventh"] for r in old["rows"]] == list(groups)
    certificate = bytearray()
    verification = []
    changed = 0
    for row in old["rows"]:
        prefix = (*seed, row["seventh"], row["eighth"])
        command = [args.search, "row", "29", "16", *map(str, prefix)]
        orig = row["tenths"]
        cells = list(
            map(
                int,
                subprocess.check_output(
                    command, input=" ".join(map(str, orig)), text=True
                ).split(),
            )
        )
        assert len(cells) == len(orig) and min(cells) >= 0
        changed += sum(x != y for x, y in zip(orig, cells, strict=True))
        certificate.extend(struct.pack(f"<{len(cells)}H", *cells))
        verification.append(
            " ".join(map(str, prefix)) + " | " + " ".join(map(str, cells))
        )
    subprocess.run(
        [args.replay, "29", "16"],
        input="\n".join(verification) + "\n",
        text=True,
        check=True,
    )
    lower31 = json.loads((HERE / "lower-31.json").read_bytes())["roots"]
    _, gold, e = finite_seed(31)
    (target,) = (r for r in lower31 if tuple(r["seed"]) == (*gold, e))
    assert sum(w for _, w, _ in target["rows"]) == 572
    proof = HERE / "fixed-29.proof.xz"
    if args.write:
        proof.write_bytes(lzma.compress(certificate))
    else:
        assert lzma.decompress(proof.read_bytes()) == certificate
    print(
        "Order 29:",
        len(groups),
        "orbits,",
        len(certificate) // 2,
        "responses,",
        changed,
        "changes.",
    )
    print(
        "Order 31:", len(target["rows"]), "orbits of the fixed six deny a finish by 15."
    )


if __name__ == "__main__":
    main()
