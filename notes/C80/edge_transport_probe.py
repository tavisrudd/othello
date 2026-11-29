#!/usr/bin/env python3
"""Trace a bounded, certified prime-grid exchange and response reuse.

Candidate selection uses the existing bitmask kernel. Replay uses the separate
determinant implementation and checks an explicit response tree without
calling either cap minimax or survivor membership.
"""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import random
import sys
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUTPUT = Path(__file__).with_name("edge-transport-q13.json")


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


SOURCE = load(ROOT / "rust/scripts/c80_causal_nonpacking.py", "edge_source")
REPLAY = load(ROOT / "notes/2026-08-30-c80-hall-helper.py", "edge_replay")


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def dependencies():
    paths = {Path(__file__).resolve()}
    for module in list(sys.modules.values()):
        file = getattr(module, "__file__", None)
        if file:
            path = Path(file).resolve()
            if path.is_relative_to(ROOT) and path.suffix == ".py":
                paths.add(path)
    return {
        str(path.relative_to(ROOT)): {"sha256": digest(path), "bytes": path.stat().st_size}
        for path in sorted(paths)
    }


def discover(states, seed):
    boundary = SOURCE.SmallBoundaryGame(13)
    game, kernel = boundary.game, boundary.kernel
    bits = SOURCE.KERNEL.GEOMETRY.bits
    rng = random.Random(seed)
    geometry = REPLAY.Game(13)
    best = None
    key_best = None
    counts = {"states": 0, "certified_roots": 0, "certified_birth_exchanges": 0,
              "first_half_birth_exchanges": 0}
    for _ in range(states):
        state = 0
        for _ in range(4):
            choices = list(bits(game.legal_mask(state)))
            if not choices:
                break
            state |= 1 << rng.choice(choices)
        counts["states"] += 1
        if state.bit_count() != 4 or kernel.omega(state) == 0 or not kernel.contains(state):
            continue
        counts["certified_roots"] += 1
        old = boundary.defects(state)
        for opponent in bits(game.legal_mask(state)):
            half = state | (1 << opponent)
            mid = boundary.defects(half)
            for reply in bits(game.legal_mask(half)):
                target = half | (1 << reply)
                after = boundary.defects(target)
                new = after - old
                if not new or kernel.omega(target) >= kernel.omega(state):
                    continue
                if not kernel.contains(target):
                    continue
                counts["certified_birth_exchanges"] += 1
                counts["first_half_birth_exchanges"] += bool((after & mid) - old)
                consumed = old - after
                records = []
                for z in sorted(new):
                    carriers = {
                        ell: [a for a in bits(state) if geometry.collinear(
                            game.cell_tuple(z), game.cell_tuple(ell), game.cell_tuple(a))]
                        for ell in sorted(consumed)
                    }
                    degree = sum(bool(value) for value in carriers.values())
                    for ell, witnesses in carriers.items():
                        if witnesses:
                            records.append((degree, z, ell, witnesses))
                if not records:
                    continue
                degree, z, ell, witnesses = min(records)
                # Prefer multi-demand exchanges, then a sparse candidate row.
                key = (-len(new), degree, len(consumed), state, opponent, reply, z, ell)
                if key_best is None or key < key_best:
                    key_best = key
                    best = {"state": boundary.cells(state),
                            "opponent": list(game.cell_tuple(opponent)),
                            "reply": list(game.cell_tuple(reply)),
                            "defect": list(game.cell_tuple(z)),
                            "label": list(game.cell_tuple(ell)),
                            "carriers": [list(game.cell_tuple(a)) for a in witnesses]}
    if best is None:
        raise RuntimeError("bounded discovery found no certified birth exchange")
    return best, counts, boundary


def points(values):
    return frozenset(tuple(value) for value in values)


def rows(values):
    return [list(value) for value in sorted(values)]


def response_certificate(boundary, state):
    """Export the already checked survivor tree as plain finite data."""
    kernel, game = boundary.kernel, boundary.game
    bits = SOURCE.KERNEL.GEOMETRY.bits
    pending, seen, result = [state], set(), []
    while pending:
        current = pending.pop()
        if current in seen:
            continue
        seen.add(current)
        assert kernel.contains(current)
        node = {"state": boundary.cells(current), "omega": kernel.omega(current)}
        if node["omega"] == 0:
            node["boundary_grundy"] = kernel.boundary_grundy(current)
            assert node["boundary_grundy"] == 0
        else:
            responses = []
            for opponent in bits(game.legal_mask(current)):
                reply = kernel.responses[(current, opponent)]
                target = current | (1 << opponent) | (1 << reply)
                assert kernel.omega(target) < node["omega"]
                responses.append({"opponent": list(game.cell_tuple(opponent)),
                                  "reply": list(game.cell_tuple(reply))})
                pending.append(target)
            node["responses"] = responses
        result.append(node)
    return sorted(result, key=lambda node: node["state"])


def trace(record):
    game = REPLAY.Game(13)
    state = points(record["state"])
    o, h, z, ell = (tuple(record[key]) for key in ("opponent", "reply", "defect", "label"))
    half, target = state | {o}, state | {o, h}
    old, mid, after = (game.defects(s) for s in (state, half, target))
    assert o in old and h in old, "retained exchange must be old-labelled"
    born_reply = after - old - mid
    carried = (after & mid) - old
    new, consumed = after - old, old - after
    assert len(after) == len(old) - len(consumed) + len(born_reply) + len(carried)

    def certificates(s, opponent):
        return [{"reply": list(r), "remaining_legal": rows(game.legal(s | {opponent, r}))}
                for r in sorted(game.legal(s | {opponent}))
                if game.is_small_boundary(s | {opponent, r})]

    @lru_cache(maxsize=None)
    def responses(s, opponent):
        defects = game.defects(s)
        result = []
        for r in sorted(game.legal(s | {opponent})):
            child = s | {opponent, r}
            d, om = game.defects(child), game.omega(child)
            result.append({"reply": list(r), "defects": rows(d), "omega": om,
                           "boundary_grundy": game.boundary_grundy(child) if om == 0 else None,
                           "terminal_winning_moves": rows(p for p in game.legal(child)
                                                          if not game.legal(child | {p})),
                           "strict_rank": len(d) < len(defects),
                           "strict_deletion": d < defects,
                           "overload_descends": game.omega(s) == 0 or om < game.omega(s),
                           "rank_zero": not d})
        return result

    old_responses = responses(state, ell)
    new_responses = responses(target, z)
    old_reuse = {tuple(r["reply"]) for r in old_responses if r["strict_deletion"]}
    new_reuse = {tuple(r["reply"]) for r in new_responses
                 if r["strict_deletion"] and r["overload_descends"]}
    old_certificates = []
    for name, s in (("before_exchange", state), ("after_opponent", half)):
        for cert in certificates(s, z):
            r = tuple(cert["reply"])
            post = target | {z}
            blockers = []
            if r in post:
                blockers.append({"kind": "selected"})
            for a in sorted(post):
                if r != a and (r[0] == a[0] or r[1] == a[1]):
                    blockers.append({"kind": "row_or_column", "selected": list(a)})
            ordered = sorted(post)
            for i, a in enumerate(ordered):
                for b in ordered[i + 1:]:
                    if r not in (a, b) and game.collinear(a, b, r):
                        blockers.append({"kind": "secant", "selected": rows((a, b))})
            legal = r in game.legal(post)
            old_certificates.append({"stage": name, **cert, "survives_as_legal_reply": legal,
                                     "still_small_boundary": legal and game.is_small_boundary(post | {r}),
                                     "blockers": blockers})
    edge_rows = []
    for demand in sorted(new):
        new_rows = responses(target, demand)
        available = {tuple(r["reply"]) for r in new_rows
                     if r["strict_deletion"] and r["overload_descends"]}
        new_boundary = {tuple(r["reply"]) for r in new_rows if r["boundary_grundy"] == 0}
        for label in sorted(consumed):
            old_rows = responses(state, label)
            previous = {tuple(r["reply"]) for r in old_rows
                        if r["strict_deletion"]}
            old_boundary = {tuple(r["reply"]) for r in old_rows
                            if r["boundary_grundy"] == 0 and r["overload_descends"]}
            common = [r for r in old_rows if tuple(r["reply"]) in game.legal(target | {demand})]
            carriers = [a for a in sorted(state) if game.collinear(demand, label, a)]
            edge_rows.append({"defect": list(demand), "label": list(label),
                              "is_edge": bool(carriers), "carriers": rows(carriers),
                              "old_deletion_replies": rows(previous),
                              "new_deletion_replies": rows(available),
                              "reused_replies": rows(previous & available),
                              "old_boundary_replies": rows(old_boundary),
                              "new_boundary_replies": rows(new_boundary),
                              "boundary_reused_replies": rows(old_boundary & new_boundary),
                              "common_legal_old_targets": common})
    demands, labels = sorted(new), sorted(consumed)
    restricted = [[labels.index(tuple(row["label"])) for row in edge_rows
                   if row["defect"] == list(demand) and row["is_edge"] and row["reused_replies"]]
                  for demand in demands]
    matching = REPLAY.maximum_matching(restricted, len(labels))
    matched = []
    for i, j in enumerate(matching):
        if j >= 0:
            pair = next(row for row in edge_rows if row["defect"] == list(demands[i])
                        and row["label"] == list(labels[j]))
            matched.append({"defect": list(demands[i]), "label": list(labels[j]),
                            "reply": pair["reused_replies"][0]})
    sound_rows = [[labels.index(tuple(row["label"])) for row in edge_rows
                   if row["defect"] == list(demand) and row["is_edge"] and row["boundary_reused_replies"]]
                  for demand in demands]
    sound_matching = REPLAY.maximum_matching(sound_rows, len(labels))
    sound_witnesses = []
    for i, j in enumerate(sound_matching):
        if j >= 0:
            pair = next(row for row in edge_rows if row["defect"] == list(demands[i])
                        and row["label"] == list(labels[j]))
            sound_witnesses.append({"defect": list(demands[i]), "label": list(labels[j]),
                                    "reply": pair["boundary_reused_replies"][0]})
    for witness in sound_witnesses:
        r, label, demand = (tuple(witness[key]) for key in ("reply", "label", "defect"))
        for side, child in (("old", state | {label, r}), ("new", target | {demand, r})):
            shell = []
            for opponent in sorted(game.legal(child)):
                replies = certificates(child, opponent)
                assert replies, "this retained witness must reach a direct rank-zero shell"
                shell.append({"opponent": list(opponent), **replies[0]})
            witness[side + "_rank_zero_shell"] = shell
    return {"old_defects": rows(old), "half_defects": rows(mid), "next_defects": rows(after),
            "new_whole_exchange": rows(new), "born_on_reply": rows(born_reply),
            "carried_first_half_births": rows(carried), "consumed_labels": rows(consumed),
            "omega": [game.omega(s) for s in (state, half, target)],
            "actual_support": [len(old), len(after)],
            "old_formula_support": len(old) - len(consumed) + len(born_reply),
            "old_label_small_certificates": certificates(state, ell),
            "label_legal_after_new_defect": ell in game.legal(target | {z}),
            "destroyed_defect_certificates": old_certificates,
            "old_label_responses": old_responses, "new_defect_responses": new_responses,
            "same_response_test": {"old_antecedent": rows(old_reuse),
                                   "new_consequent": rows(new_reuse),
                                   "intersection": rows(old_reuse & new_reuse)},
            "all_demand_label_pairs": edge_rows,
            "response_reuse_matching": matched,
            "response_reuse_saturates": len(matched) == len(demands),
            "boundary_reuse_matching": sound_witnesses,
            "boundary_reuse_saturates": len(sound_witnesses) == len(demands)}


def cross_check(record, traced):
    """Check defect/certificate/response data against the bitmask implementation."""
    boundary = SOURCE.SmallBoundaryGame(13)
    game, kernel = boundary.game, boundary.kernel
    bits = SOURCE.KERNEL.GEOMETRY.bits

    def mask(values):
        return sum(1 << (x * 13 + y) for x, y in values)

    def cells(indices):
        return sorted(list(game.cell_tuple(i)) for i in indices)

    state = mask(record["state"])
    half = state | mask([record["opponent"]])
    target = half | mask([record["reply"]])
    old, mid, after = (boundary.defects(s) for s in (state, half, target))
    assert cells(old) == traced["old_defects"]
    assert cells(mid) == traced["half_defects"]
    assert cells(after) == traced["next_defects"]
    assert [kernel.omega(s) for s in (state, half, target)] == traced["omega"]

    def deletion_replies(s, opponent, require_overload):
        before = boundary.defects(s)
        result = []
        for r in bits(game.legal_mask(s | (1 << opponent))):
            child = s | (1 << opponent) | (1 << r)
            if boundary.defects(child) < before and (not require_overload or
                    kernel.omega(s) == 0 or kernel.omega(child) < kernel.omega(s)):
                result.append(r)
        return cells(result)

    for row in traced["all_demand_label_pairs"]:
        label, demand = row["label"], row["defect"]
        assert deletion_replies(state, label[0] * 13 + label[1], False) == row["old_deletion_replies"]
        assert deletion_replies(target, demand[0] * 13 + demand[1], True) == row["new_deletion_replies"]
        for s, opponent, key in ((state, label, "old_boundary_replies"),
                                 (target, demand, "new_boundary_replies")):
            op = mask([opponent])
            available = [r for r in bits(game.legal_mask(s | op))
                         if kernel.omega(s | op | (1 << r)) == 0
                         and kernel.boundary_grundy(s | op | (1 << r)) == 0
                         and (s != state or kernel.omega(s | op | (1 << r)) < kernel.omega(s))]
            assert cells(available) == row[key]
        for common in row["common_legal_old_targets"]:
            child = state | mask([label, common["reply"]])
            assert kernel.omega(child) == common["omega"]
            if common["omega"] == 0:
                assert kernel.boundary_grundy(child) == common["boundary_grundy"]
            wins = [r for r in bits(game.legal_mask(child)) if game.legal_mask(child | (1 << r)) == 0]
            assert cells(wins) == common["terminal_winning_moves"]
    for item in traced["destroyed_defect_certificates"]:
        s = state if item["stage"] == "before_exchange" else half
        child = s | mask([record["defect"], item["reply"]])
        assert boundary.is_small_boundary(child)
        assert boundary.cells(game.legal_mask(child)) == item["remaining_legal"]
    # Injective assignment plus an explicit common response certifies this
    # finite strengthened graph. It says nothing about all other exchanges.
    matched = traced["response_reuse_matching"]
    assert len({tuple(row["label"]) for row in matched}) == len(matched)
    assert len({tuple(row["defect"]) for row in matched}) == len(matched)
    for witness in matched:
        pair = next(row for row in traced["all_demand_label_pairs"]
                    if row["defect"] == witness["defect"] and row["label"] == witness["label"])
        assert pair["is_edge"] and witness["reply"] in pair["reused_replies"]
    sound = traced["boundary_reuse_matching"]
    assert len({tuple(row["label"]) for row in sound}) == len(sound)
    assert len({tuple(row["defect"]) for row in sound}) == len(sound)
    for witness in sound:
        pair = next(row for row in traced["all_demand_label_pairs"]
                    if row["defect"] == witness["defect"] and row["label"] == witness["label"])
        assert pair["is_edge"] and witness["reply"] in pair["boundary_reused_replies"]
        for side, s, opponent in (("old", state, witness["label"]),
                                  ("new", target, witness["defect"])):
            child = s | mask([opponent, witness["reply"]])
            shell = witness[side + "_rank_zero_shell"]
            assert [r["opponent"] for r in shell] == boundary.cells(game.legal_mask(child))
            for response in shell:
                after = child | mask([response["opponent"], response["reply"]])
                assert mask([response["reply"]]) & game.legal_mask(child | mask([response["opponent"]]))
                assert boundary.is_small_boundary(after)
                assert boundary.cells(game.legal_mask(after)) == response["remaining_legal"]
    return {"defect_loci": 3, "response_pairs": len(traced["all_demand_label_pairs"]),
            "destroyed_certificates": len(traced["destroyed_defect_certificates"])}


def verify_certificate(record, certificate):
    game = REPLAY.Game(13)
    by_state = {points(row["state"]): row for row in certificate}
    root = points(record["state"])
    prefix = frozenset()
    for point in sorted(root):
        assert point in game.legal(prefix)
        prefix = prefix | {point}
    target = root | {tuple(record["opponent"]), tuple(record["reply"])}
    assert tuple(record["opponent"]) in game.legal(root)
    assert tuple(record["reply"]) in game.legal(root | {tuple(record["opponent"])})
    assert game.omega(target) < game.omega(root)
    pending, seen = [root, target], set()
    while pending:
        s = pending.pop()
        if s in seen:
            continue
        seen.add(s)
        row = by_state[s]
        assert row["omega"] == game.omega(s)
        if row["omega"] == 0:
            assert row["boundary_grundy"] == game.boundary_grundy(s) == 0
            continue
        replies = {tuple(r["opponent"]): tuple(r["reply"]) for r in row["responses"]}
        assert len(replies) == len(row["responses"])
        assert set(replies) == set(game.legal(s))
        for opponent, reply in replies.items():
            assert reply in game.legal(s | {opponent})
            child = s | {opponent, reply}
            assert game.omega(child) < game.omega(s)
            pending.append(child)
    assert seen == set(by_state)
    return len(seen)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--discover", action="store_true")
    parser.add_argument("--check", action="store_true", help="replay the retained evidence (the default)")
    parser.add_argument("--states", type=int, default=16)
    parser.add_argument("--seed", type=int, default=98508030)
    parser.add_argument("--output", type=Path, default=OUTPUT)
    args = parser.parse_args()
    if args.check and args.discover:
        parser.error("choose --discover or --check")
    if args.discover:
        record, counts, boundary = discover(args.states, args.seed)
        state = sum(1 << (x * 13 + y) for x, y in record["state"])
        target = state | (1 << (record["opponent"][0] * 13 + record["opponent"][1]))
        target |= 1 << (record["reply"][0] * 13 + record["reply"][1])
        cert = {json.dumps(row["state"]): row for s in (state, target)
                for row in response_certificate(boundary, s)}
        cert = sorted(cert.values(), key=lambda row: row["state"])
        evidence = {"schema": "cap-edge-transport/v1", "field_order": 13,
                    "runtime": {"python": sys.version.split()[0], "implementation": sys.implementation.name},
                    "selection": {"states": args.states, "seed": args.seed, "counts": counts},
                    "exchange": record, "trace": trace(record), "survivor_certificate": cert,
                    "source_files": dependencies()}
        evidence["checked_survivor_nodes"] = verify_certificate(record, cert)
        evidence["bitmask_cross_check"] = cross_check(record, evidence["trace"])
        args.output.write_text(json.dumps(evidence, indent=2, sort_keys=True) + "\n")
    else:
        evidence = json.loads(args.output.read_text())
        assert evidence["schema"] == "cap-edge-transport/v1" and evidence["field_order"] == 13
        for name, metadata in evidence["source_files"].items():
            path = ROOT / name
            assert digest(path) == metadata["sha256"], name
            assert path.stat().st_size == metadata["bytes"], name
        assert trace(evidence["exchange"]) == evidence["trace"]
        assert verify_certificate(evidence["exchange"], evidence["survivor_certificate"]) == evidence["checked_survivor_nodes"]
        assert cross_check(evidence["exchange"], evidence["trace"]) == evidence["bitmask_cross_check"]
    print(json.dumps({"exchange": evidence["exchange"], "selection": evidence["selection"],
                      "support": evidence["trace"]["actual_support"],
                      "carried_births": evidence["trace"]["carried_first_half_births"],
                      "boundary_reuse_saturates": evidence["trace"]["boundary_reuse_saturates"],
                      "boundary_reuse_matching": evidence["trace"]["boundary_reuse_matching"],
                      "checked_survivor_nodes": evidence["checked_survivor_nodes"]}, sort_keys=True))


if __name__ == "__main__":
    main()
