"""Fit each last response to the tighter cap-game deadline."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from functools import partial
import json
import lzma
import os
from pathlib import Path
import struct
import subprocess
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "C1299"))
from finish import leaves  # noqa: E402


def run_row(binary, q, limit, folder, item):
    i, (seed, old) = item
    path = folder / f"{i}.bin"
    if not path.exists():
        cmd = [binary, "row", str(q), str(limit), *map(str, seed)]
        output = subprocess.check_output(cmd, input=" ".join(map(str, old)), text=True)
        choices = list(map(int, output.split()))
        assert len(choices) == len(old)
        temp = path.with_suffix(f".{os.getpid()}.tmp")
        temp.write_bytes(struct.pack(f"<{len(choices)}h", *choices))
        temp.replace(path)
    return path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("order", type=int, choices=(29, 31))
    parser.add_argument("work", type=Path)
    parser.add_argument("binary", type=Path)
    parser.add_argument("--jobs", type=int, default=8)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    q = args.order
    limit = 16 if q == 29 else 17
    folder = args.work / f"rows-{q}-{limit}"
    folder.mkdir(exist_ok=True, parents=True)
    rows = list(leaves(q))
    chunks = []
    exceptions = []
    changed = 0
    with ThreadPoolExecutor(args.jobs) as pool:
        work = partial(run_row, args.binary, q, limit, folder)
        for i, path in enumerate(pool.map(work, enumerate(rows))):
            seed, old = rows[i]
            data = path.read_bytes()
            chunks.append(data)
            choices = struct.unpack(f"<{len(old)}h", data)
            changed += sum(x != y for x, y in zip(old, choices, strict=True))
            exceptions.extend([i, j] for j, x in enumerate(choices) if x < 0)
    raw = b"".join(chunks)
    result = dict(
        q=q,
        deadline=limit,
        rows=len(rows),
        choices=len(raw) // 2,
        changed=changed,
        exceptions=exceptions,
    )
    dest = HERE / f"upper-{q}"
    if args.write:
        dest.with_suffix(".proof.xz").write_bytes(lzma.compress(raw))
        dest.with_suffix(".json").write_text(json.dumps(result, indent=2) + "\n")
    else:
        assert raw == lzma.decompress(dest.with_suffix(".proof.xz").read_bytes())
        assert result == json.loads(dest.with_suffix(".json").read_bytes())
    print(q, len(rows), changed, len(exceptions), flush=True)


if __name__ == "__main__":
    main()
