#!/usr/bin/env python3
"""Replay the three retained positive-overload replacement exchanges."""

from __future__ import annotations

import argparse
from functools import lru_cache
from itertools import combinations
import json
from pathlib import Path
import sys

import incidence_packet_probe as packet

base = packet.BASE
source = base.SOURCE
q = 23
output = Path(__file__).with_name("live-transport-q23.json")


def cases():
    lineage = source.LINEAGE
    yield "type_i", lineage.T_CELLS, lineage.OPPONENT, lineage.REPLY
    for row in source.load_representatives()[1:]:
        yield row["name"], row["state"][:-1], row["state"][-1], row["causal_half_move"]


def compile_case(game, name, points, opponent, reply):
    _, quartet, terminal_pair = packet.detectors(game)
    state = base.points(points)
    opponent, reply = tuple(opponent), tuple(reply)
    half = state | {opponent}
    successor = half | {reply}
    d0, d1, d2 = map(game.defects, (state, half, successor))
    births, labels = sorted(d2 - d0), sorted(d0 - d2)
    assert len(births) == 1
    assert {opponent, reply} <= d0
    omega = [game.omega(s) for s in (state, half, successor)]
    assert 0 < omega[2] < omega[0]
    defect, = births

    @lru_cache(maxsize=None)
    def losing(s):
        return not any(losing(s | {p}) for p in game.legal(s))

    reply_rows = []
    for r in sorted(game.legal(successor | {defect})):
        end = successor | {defect, r}
        reply_rows.append({
            "reply": list(r), "legal_locus": base.rows(game.legal(end)),
            "omega": game.omega(end), "losing": losing(end),
            "quartet": quartet(end), "terminal_pair": terminal_pair(end),
        })
    graph = {"fixed": [], "terminal_pair": []}
    for label in labels:
        carriers = [p for p in sorted(state) if game.collinear(p, label, defect)]
        for key in graph:
            witnesses = []
            for row in reply_rows:
                guard = "quartet" if key == "fixed" else "terminal_pair"
                if row[guard] is None:
                    continue
                new_r = tuple(row["reply"])
                for a in carriers:
                    for old_r in sorted(game.legal(state | {label})):
                        if not game.collinear(a, old_r, new_r):
                            continue
                        old_end = state | {label, old_r}
                        old_guard = terminal_pair(old_end)
                        if old_guard is not None:
                            witnesses.append({
                                "label": list(label), "carrier": list(a),
                                "old_reply": list(old_r), "new_reply": row["reply"],
                                "old_endpoint": old_guard, "new_endpoint": row[guard],
                                "old_terminal_lengths": packet.terminal_lengths(game, old_end),
                            })
            if witnesses:
                graph[key].append(witnesses[0])
    return {
        "type": name, "state": base.rows(state),
        "opponent": list(opponent), "reply": list(reply), "omega": omega,
        "defect_loci": [base.rows(d) for d in (d0, d1, d2)],
        "carried_births": base.rows((d2 & d1) - d0), "births": base.rows(births),
        "consumed_labels": base.rows(labels), "new_responses": reply_rows,
        "edges": graph,
        "deficient_sets": {key: [] if edges else base.rows(births) for key, edges in graph.items()},
    }


def verify_case(boundary, row, certificate):
    """Replay incidence with bitmasks and admission with determinants."""
    game, kernel = boundary.game, boundary.kernel
    bits = source.KERNEL.GEOMETRY.bits
    direct = base.REPLAY.Game(q)

    def mask(points):
        return sum(1 << (x * q + y) for x, y in points)

    def coords(value):
        return boundary.cells(value)

    state = mask(row["state"])
    half = state | mask([row["opponent"]])
    successor = half | mask([row["reply"]])
    assert [kernel.omega(s) for s in (state, half, successor)] == row["omega"]
    defects = [coords(sum(1 << i for i in boundary.defects(s))) for s in (state, half, successor)]
    assert defects == row["defect_loci"]
    defect = mask(row["births"])

    @lru_cache(maxsize=None)
    def lengths(s):
        moves = game.legal_mask(s)
        if not moves:
            return frozenset({0})
        return frozenset(n + 1 for p in bits(moves) for n in lengths(s | (1 << p)))

    @lru_cache(maxsize=None)
    def losing(s):
        return not any(losing(s | (1 << p)) for p in bits(game.legal_mask(s)))

    def terminates_in_pair(s):
        moves = tuple(bits(game.legal_mask(s)))
        compatible = {
            p: game.legal_mask(s | (1 << p))
            for p in moves
        }
        return bool(moves) and all(compatible.values()) and all(
            not (compatible[p] & compatible[r]) for p, r in combinations(moves, 2)
            if compatible[p] & (1 << r)
        )

    def independent_quartet(s):
        return game.legal_mask(s).bit_count() == 4 and lengths(s) == {4}

    expected_replies = coords(game.legal_mask(successor | defect))
    assert expected_replies == [r["reply"] for r in row["new_responses"]]
    for r in row["new_responses"]:
        end = successor | defect | mask([r["reply"]])
        assert r["legal_locus"] == coords(game.legal_mask(end))
        assert r["omega"] == kernel.omega(end)
        assert r["losing"] == losing(end)
        assert (r["quartet"] is not None) == independent_quartet(end)
        assert (r["terminal_pair"] is not None) == terminates_in_pair(end)

    def collinear(a, b, c):
        x, y = a
        return ((b[0] - x) * (c[1] - y) - (b[1] - y) * (c[0] - x)) % q == 0

    for key, guard in (("fixed", independent_quartet), ("terminal_pair", terminates_in_pair)):
        found = []
        for label in row["consumed_labels"]:
            labeled = state | mask([label])
            carriers = [a for a in row["state"] if collinear(a, label, row["births"][0])]
            new_replies = [r for r in expected_replies if guard(successor | defect | mask([r]))]
            if any(collinear(a, r, t) and terminates_in_pair(labeled | mask([r]))
                   for a in carriers for r in coords(game.legal_mask(labeled)) for t in new_replies):
                found.append(label)
        assert found == [w["label"] for w in row["edges"][key]]
        for witness in row["edges"][key]:
            a, r, t = (witness[k] for k in ("carrier", "old_reply", "new_reply"))
            old_half = state | mask([witness["label"]])
            new_half = successor | defect
            assert a in row["state"] and collinear(a, witness["label"], row["births"][0])
            assert collinear(a, r, t)
            assert r in coords(game.legal_mask(old_half)) and t in expected_replies
            assert lengths(old_half | mask([r])) == {2}
            assert guard(new_half | mask([t]))

    root, half, successor = map(base.points, (row["state"],
        row["state"] + [row["opponent"]], row["state"] + [row["opponent"], row["reply"]]))
    prefix = frozenset()
    for p in sorted(root):
        assert p in direct.legal(prefix)
        prefix |= {p}
    assert tuple(row["opponent"]) in direct.legal(root)
    assert tuple(row["reply"]) in direct.legal(half)
    nodes = {base.points(node["state"]): node for node in certificate}
    pending, seen = [root, successor], set()
    while pending:
        current = pending.pop()
        if current in seen:
            continue
        seen.add(current)
        node = nodes[current]
        assert direct.omega(current) == node["omega"]
        if node["omega"] == 0:
            assert direct.boundary_grundy(current) == node["boundary_grundy"] == 0
            continue
        replies = {tuple(r["opponent"]): tuple(r["reply"]) for r in node["responses"]}
        assert len(replies) == len(node["responses"])
        assert replies.keys() == direct.legal(current)
        for o, h in replies.items():
            assert h in direct.legal(current | {o})
            next_state = current | {o, h}
            assert direct.omega(next_state) < node["omega"]
            pending.append(next_state)
    assert seen == nodes.keys()
    return len(seen)


def generate():
    direct = base.REPLAY.Game(q)
    boundary = source.SmallBoundaryGame(q)
    records = []
    for case in cases():
        row = compile_case(direct, *case)
        state = sum(1 << (x * q + y) for x, y in row["state"])
        successor = state | sum(1 << (x * q + y) for x, y in (row["opponent"], row["reply"]))
        nodes = {tuple(map(tuple, n["state"])): n
                 for s in (state, successor) for n in base.response_certificate(boundary, s)}
        certificate = [nodes[k] for k in sorted(nodes)]
        row["checked_nodes"] = verify_case(boundary, row, certificate)
        row["certificate"] = certificate
        records.append(row)
    inputs = (source.TYPE_II_CERT, source.TYPE_III_CERT)
    return {
        "schema": "cap-live-transport/v1", "field_order": q,
        "runtime": {"python": sys.version.split()[0], "implementation": sys.implementation.name},
        "fixed_rule": packet.PENCIL_RULE,
        "alternative": "same carrier and old guard, with terminal-pair guard on the new side",
        "inputs": {str(p.relative_to(base.ROOT)): base.digest(p) for p in inputs},
        "source_files": base.dependencies(), "records": records,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    actions = parser.add_mutually_exclusive_group(required=True)
    actions.add_argument("--write", action="store_true")
    actions.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if args.write:
        data = generate()
        output.write_text(json.dumps(data, sort_keys=True, separators=(",", ":")) + "\n")
    else:
        data = json.loads(output.read_text())
        for path, sha in data["inputs"].items():
            assert base.digest(base.ROOT / path) == sha
        assert base.dependencies() == data["source_files"]
        assert data["fixed_rule"] == packet.PENCIL_RULE
        assert data["field_order"] == q
        assert data["schema"] == "cap-live-transport/v1"
        boundary = source.SmallBoundaryGame(q)
        for case, row in zip(cases(), data["records"], strict=True):
            assert compile_case(base.REPLAY.Game(q), *case) == {
                k: v for k, v in row.items() if k not in {"certificate", "checked_nodes"}
            }
            assert verify_case(boundary, row, row["certificate"]) == row["checked_nodes"]
    for row in data["records"]:
        print(row["type"], row["omega"], row["births"], row["carried_births"],
              {key: len(edges) for key, edges in row["edges"].items()}, row["checked_nodes"])


if __name__ == "__main__":
    main()
