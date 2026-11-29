"""Classify every reply in the archived q=23 rank-zero obstruction."""

from functools import cache
import json
from pathlib import Path
import sys

import incidence_packet_probe as packet

base = packet.BASE
archive = base.ROOT / "notes/2026-07-25-c80-q23-canonical-rank-zero-sweep.json"


def generate():
    q = 23
    stop = json.loads(archive.read_text())["stop"]
    (obligation,) = stop["R0_failure_obligations"]
    opponent = tuple(obligation["defect_opponent"])
    marked = tuple(obligation["F_d_witness_reply"])
    end = frozenset(map(tuple, obligation["next_state_cells"]))
    state = end - {opponent, marked}
    half = state | {opponent}
    direct = base.REPLAY.Game(q)
    boundary = base.SOURCE.SmallBoundaryGame(q)
    bits = base.SOURCE.KERNEL.GEOMETRY.bits
    _, _, terminal_pair = packet.detectors(direct)

    def mask(s):
        return sum(1 << (q * x + y) for x, y in s)

    @cache
    def losing(s):
        return not any(losing(s | {p}) for p in direct.legal(s))

    @cache
    def bit_losing(s):
        return not any(
            bit_losing(s | (1 << p)) for p in bits(boundary.game.legal_mask(s))
        )

    assert opponent in direct.defects(state)
    outer_half = state - {tuple(stop["outer_reply"])}
    old = outer_half - {tuple(stop["outer_opponent"])}
    inherited = all(opponent in direct.defects(s) for s in (old, outer_half))
    assert inherited
    assert q * opponent[0] + opponent[1] in boundary.defects(mask(state))
    assert (
        direct.omega(state)
        == stop["target_omega"]
        == boundary.kernel.omega(mask(state))
    )
    assert mask(direct.legal(half)) == boundary.game.legal_mask(mask(half))
    replies = []
    for r in sorted(direct.legal(half)):
        child = half | {r}
        outcome = losing(child)
        omega = direct.omega(child)
        assert outcome == bit_losing(mask(child)) and omega == boundary.kernel.omega(
            mask(child)
        )
        replies.append({"reply": r, "omega": omega, "value": "P" if outcome else "N"})
    assert [tuple(row["reply"]) for row in replies if row["value"] == "P"] == [marked]

    responses = []
    for x in sorted(direct.legal(end)):
        for y in sorted(direct.legal(end | {x})):
            target = end | {x, y}
            if not direct.legal(target) or terminal_pair(target) is not None:
                assert (
                    bit_losing(mask(target))
                    and boundary.kernel.omega(mask(target)) == 0
                )
                responses.append(
                    {"opponent": x, "reply": y, "remaining": len(direct.legal(target))}
                )
                break
        else:
            raise ValueError(f"uncovered move {x}")
    return {
        "q": q,
        "state": sorted(state),
        "opponent": opponent,
        "inherited": inherited,
        "omega": direct.omega(state),
        "replies": replies,
        "winning_reply_continuation": responses,
    }


if __name__ == "__main__":
    contents = json.dumps(generate(), sort_keys=True, indent=1) + "\n"
    output = Path(__file__).with_name("live-reply-q23.json")
    if sys.argv[1:] == ["--check"]:
        if contents != output.read_text():
            raise SystemExit("live-reply certificate differs")
    elif sys.argv[1:] == ["--write"]:
        output.write_text(contents)
    else:
        raise SystemExit("pass --check or --write")
