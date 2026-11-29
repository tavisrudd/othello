"""Replay three ninth moves from the same eight-point position."""

import argparse
import json
from pathlib import Path
import subprocess

from classify import line
from pairs import HERE, all_orbits
from repair import moves


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("replay", type=Path)
    p.add_argument("--search", type=Path, help="regenerate each complete response row")
    p.add_argument("--write", action="store_true")
    args = p.parse_args()
    if args.write and not args.search:
        p.error("--write requires --search")
    path = HERE / "ninth-31.json"
    seed, _ = all_orbits(31)
    eight = (*seed, 3, 97)
    cases = [
        (17, 783, (*eight, 783), eight),
        (18, 216, (*eight, 216, 397), (*eight, 216)),
        (19, 794, (*eight, 794), (*eight, 794, 315)),
    ]
    saved = None if args.search else json.loads(path.read_text())["outcomes"]
    rows = []
    for i, (finish, ninth, upper, lower) in enumerate(cases):
        choices = (
            moves(args.search, "cover", 31, finish, upper)
            if args.search
            else saved[i]["responses"]
        )
        assert choices and min(choices) >= 0
        for limit, record in (
            (finish, line(upper, choices)),
            (finish - 2, line(lower)),
        ):
            subprocess.run(
                [args.replay, "31", str(limit)],
                input=record + "\n",
                text=True,
                check=True,
            )
        rows.append(
            dict(
                ninth=ninth,
                finish=finish,
                winner=1 if finish % 2 else 2,
                upper_prefix=upper,
                delay_prefix=lower,
                responses=choices,
            )
        )
    text = (
        json.dumps(dict(q=31, finite_eight=eight, outcomes=rows), separators=(",", ":"))
        + "\n"
    )
    if args.write:
        path.write_text(text)
    else:
        assert path.read_text() == text
    print("Three ninth moves certify first in 17, second in 18, and first in 19.")


if __name__ == "__main__":
    main()
