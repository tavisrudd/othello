"""Deny the previous winning deadline from projectively covering openings."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import json
import subprocess
from openings import HERE, legal, roots


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("order", type=int, choices=(29, 31))
    parser.add_argument("work", type=Path)
    parser.add_argument("binary", type=Path)
    parser.add_argument("--jobs", type=int, default=8)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    q = args.order
    limit = 14 if q == 29 else 15
    dest = HERE / f"lower-{q}.json"
    known = None if args.write else json.loads(dest.read_bytes())
    seeds = [tuple(r["seed"]) for r in known["roots"]] if known else None
    groups = roots(q, seeds)
    print(q, [(s, len(g)) for s, g in groups], flush=True)
    folder = args.work / f"lower-{q}"
    folder.mkdir(parents=True, exist_ok=True)

    def one(item):
        i, seed, p, weight = item
        outfile = folder / f"{i}-{p}.txt"
        if known:
            reply = next(r[2] for r in known["roots"][i]["rows"] if r[0] == p)
            candidates = [reply]
        elif outfile.exists():
            candidates = [int(outfile.read_text())]
        else:
            candidates = sorted(legal(q, (*seed, p)))
        for r in candidates:
            out = subprocess.check_output(
                [args.binary, "value", str(q), str(limit), *map(str, (*seed, p, r))],
                text=True,
            )
            if out.strip() == "0":
                outfile.write_text(str(r))
                return [p, weight, r]
        raise ValueError(f"no delaying reply for {seed} {p}")

    records = []
    with ThreadPoolExecutor(args.jobs) as pool:
        for i, (seed, group) in enumerate(groups):
            rows = list(pool.map(one, [(i, seed, p, w) for p, w in group.items()]))
            records.append(dict(seed=seed, rows=rows))
    result = (
        json.dumps(dict(q=q, denied_deadline=limit, roots=records), indent=2) + "\n"
    )
    if args.write:
        dest.write_text(result)
    else:
        assert result == dest.read_text()
    print(q, "denied", limit, flush=True)


if __name__ == "__main__":
    main()
