"""Change an earlier winning move where the old choice misses the deadline."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import json
import lzma
import os
import struct
import subprocess
import time

from upper import HERE, leaves


def moves(binary, mode, q, limit, seed):
    out = subprocess.check_output(
        [binary, mode, str(q), str(limit), *map(str, seed)], text=True
    )
    return list(map(int, out.split()))


def repair_row(folder, binary, q, limit, item):
    i, seed = item
    dest = folder / f"{i}.bin"
    if dest.exists():
        return
    candidates = moves(binary, "candidates", q, limit, seed[:-1])
    for x in candidates:
        if x == seed[-1]:
            continue
        choices = moves(binary, "cover", q, limit, (*seed[:-1], x))
        if choices != [-1]:
            result = [x, *choices]
            break
    else:
        result = [-1]
    stage = dest.with_suffix(f".{os.getpid()}.tmp")
    stage.write_bytes(struct.pack(f"<{len(result)}h", *result))
    stage.replace(dest)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("order", type=int, choices=(29, 31))
    p.add_argument("work", type=Path)
    p.add_argument("binary", type=Path)
    p.add_argument("--jobs", type=int, default=6)
    p.add_argument("--write", action="store_true")
    args = p.parse_args()
    q = args.order
    limit = 16 if q == 29 else 17
    rows = list(leaves(q))
    source = args.work / f"rows-{q}-{limit}"
    folder = args.work / f"repairs-{q}-{limit}"
    folder.mkdir(parents=True, exist_ok=True)
    pending = set(range(len(rows)))
    jobs = {}
    with ThreadPoolExecutor(args.jobs) as pool:
        while pending:
            for i in sorted(pending):
                path = source / f"{i}.bin"
                if not path.exists():
                    continue
                pending.remove(i)
                data = path.read_bytes()
                if any(x[0] == -1 for x in struct.iter_unpack("<h", data)):
                    jobs[i] = pool.submit(
                        repair_row, folder, args.binary, q, limit, (i, rows[i][0])
                    )
            if pending:
                time.sleep(3)
        for future in jobs.values():
            future.result()
    records = []
    raw = bytearray()
    for i in sorted(jobs):
        data = (folder / f"{i}.bin").read_bytes()
        (x,) = struct.unpack_from("<h", data)
        records.append([i, x, len(data) // 2 - 1])
        raw.extend(data[2:])
    result = json.dumps(dict(q=q, deadline=limit, repairs=records), indent=2) + "\n"
    dest = HERE / f"repairs-{q}"
    if args.write:
        dest.with_suffix(".json").write_text(result)
        dest.with_suffix(".proof.xz").write_bytes(lzma.compress(raw))
    else:
        assert dest.with_suffix(".json").read_text() == result
        assert lzma.decompress(dest.with_suffix(".proof.xz").read_bytes()) == raw
    print(q, len(jobs), sum(x < 0 for _, x, _ in records), flush=True)


if __name__ == "__main__":
    main()
