#!/usr/bin/env python3
"""Test a fixed path-to-independent-quartet response packet.

Packet admission uses only legality, incidence, and exact legal-locus coverage.
The existing survivor kernel selects the finite test exchange separately.
"""

from __future__ import annotations

import argparse
from collections import Counter
from functools import lru_cache
import itertools
import json
from pathlib import Path
import random
import sys

import edge_transport_probe as BASE

ROOT = BASE.ROOT
OUTPUT = Path(__file__).with_name("incidence-packet-q13.json")
REFERENCE = Path(__file__).with_name("edge-transport-q13.json")
COPYCAT = BASE.load(ROOT / "rust/scripts/c80_adaptive_copycat_survivor.py", "packet_copycat")
RULE = {
    "name": "path-to-independent-quartet/v1",
    "edge": "new defect and consumed label share a pre-exchange selected carrier",
    "reply": "one unchanged point is legal on both sides",
    "old_target": "exactly four legal points with pair-conflict graph a four-vertex path",
    "new_target": "exactly four legal points, all pairs compatible, all triples noncollinear",
    "outcome": "every maximal old continuation has length two; every new continuation has length four",
}
TERMINAL_RULE = {
    "name": "terminal-pair-to-independent-quartet/v1",
    "relationship": "separate sufficient fallback after the fixed four-point packet failed",
    "old_target": "every legal point has a compatible partner, and no three legal points are pairwise compatible",
    "new_target": RULE["new_target"],
    "outcome": "every maximal old continuation has length two; every new continuation has length four",
    "scope": "terminal-pair branch of the existing small-boundary shell; no new uniform coverage claim",
}
PENCIL_RULE = {
    "name": "same-carrier-response-motion/v1",
    "old_target": TERMINAL_RULE["old_target"],
    "new_target": RULE["new_target"],
    "unchanged": "a common response satisfying both endpoint guards",
    "changed": "distinct old and new responses lie on one line through the same pre-exchange carrier witnessing the defect-label edge",
    "scope": "bounded follow-up on the retained collision; endpoint guards, not collinearity alone, prove continuation",
}


def conflict_witnesses(game, state, left, right):
    witnesses = []
    if left[0] == right[0]:
        witnesses.append({"kind": "row_infinity"})
    if left[1] == right[1]:
        witnesses.append({"kind": "column_infinity"})
    witnesses.extend({"kind": "selected_carrier", "point": list(p)}
                     for p in sorted(state) if game.collinear(p, left, right))
    return witnesses


def terminal_lengths(game, state):
    """Enumerate only the displayed finite four-point continuation."""
    result = Counter()

    def visit(current, depth):
        legal = game.legal(current)
        if not legal:
            result[depth] += 1
        else:
            assert depth < 4
            for point in sorted(legal):
                visit(current | {point}, depth + 1)

    visit(state, 0)
    return {str(k): result[k] for k in sorted(result)}


def detectors(game):
    @lru_cache(maxsize=None)
    def path(state):
        legal = sorted(game.legal(state))
        if len(legal) != 4:
            return None
        conflicts = {frozenset((a, b)) for a, b in itertools.combinations(legal, 2)
                     if not game.legal_point(state | {a}, b)}
        for order in itertools.permutations(legal):
            expected = {frozenset(order[i:i + 2]) for i in range(3)}
            if conflicts == expected:
                return {"legal_locus": BASE.rows(legal), "path_order": [list(p) for p in order],
                        "conflict_carriers": [{"pair": [list(order[i]), list(order[i + 1])],
                                               "witnesses": conflict_witnesses(game, state, order[i], order[i + 1])}
                                              for i in range(3)]}
        return None

    @lru_cache(maxsize=None)
    def quartet(state):
        legal = sorted(game.legal(state))
        if len(legal) != 4:
            return None
        if any(not game.legal_point(state | {a}, b) for a, b in itertools.combinations(legal, 2)):
            return None
        if any(game.collinear(*triple) for triple in itertools.combinations(legal, 3)):
            return None
        return {"legal_locus": BASE.rows(legal), "noncollinear_triples": [BASE.rows(t) for t in itertools.combinations(legal, 3)]}

    @lru_cache(maxsize=None)
    def terminal_pair(state):
        legal = sorted(game.legal(state))
        compatible = {p: set() for p in legal}
        pairs = []
        for a, b in itertools.combinations(legal, 2):
            if game.legal_point(state | {a}, b):
                compatible[a].add(b)
                compatible[b].add(a)
                pairs.append([list(a), list(b)])
        if not legal or any(not compatible[p] for p in legal):
            return None
        if any(compatible[a] & compatible[b] for a in legal for b in compatible[a]):
            return None
        return {"legal_locus": BASE.rows(legal), "compatible_pairs": pairs,
                "partner_degrees": [len(compatible[p]) for p in legal]}

    return path, quartet, terminal_pair


def select_second(reference, states=16, seed=98508030, extra_profiles=()):
    boundary = BASE.SOURCE.SmallBoundaryGame(13)
    game, kernel = boundary.game, boundary.kernel
    bits = BASE.SOURCE.KERNEL.GEOMETRY.bits
    rng = random.Random(seed)
    excluded = BASE.points(reference["exchange"]["state"])
    excluded_profile = (reference["trace"]["omega"][0], len(reference["trace"]["old_defects"]))
    excluded_profiles = {excluded_profile, *extra_profiles}
    counts = {"sampled_roots": 0, "certified_roots": 0, "eligible_exchanges": 0,
              "eligible_multi_demand_exchanges": 0}
    candidates = []
    for _ in range(states):
        state = 0
        for _ in range(4):
            legal = list(bits(game.legal_mask(state)))
            if not legal:
                break
            state |= 1 << rng.choice(legal)
        counts["sampled_roots"] += 1
        if state.bit_count() != 4 or not kernel.contains(state):
            continue
        counts["certified_roots"] += 1
        old = boundary.defects(state)
        if BASE.points(boundary.cells(state)) == excluded or (kernel.omega(state), len(old)) in excluded_profiles:
            continue
        for opponent in sorted(old):
            half = state | (1 << opponent)
            for reply in bits(game.legal_mask(half)):
                if reply not in old:
                    continue
                target = half | (1 << reply)
                births = boundary.defects(target) - old
                if not births:
                    continue
                if kernel.omega(target) >= kernel.omega(state) or not kernel.contains(target):
                    continue
                counts["eligible_exchanges"] += 1
                counts["eligible_multi_demand_exchanges"] += len(births) > 1
                candidates.append((state, opponent, reply))
    if not candidates:
        raise RuntimeError("no second certified birth exchange in the fixed domain")
    state, opponent, reply = min(candidates)
    return {"state": boundary.cells(state), "opponent": list(game.cell_tuple(opponent)),
            "reply": list(game.cell_tuple(reply))}, counts, boundary


def compile_exchange(exchange):
    game = BASE.REPLAY.Game(13)
    path, quartet, terminal_pair = detectors(game)
    state = BASE.points(exchange["state"])
    o, h = tuple(exchange["opponent"]), tuple(exchange["reply"])
    half, target = state | {o}, state | {o, h}
    old, mid, after = (game.defects(s) for s in (state, half, target))
    assert o in old and h in old
    demands, labels = sorted(after - old), sorted(old - after)
    rows, accepted, comparisons = [], [], []
    fallback_rows, fallback_accepted = [], []

    @lru_cache(maxsize=None)
    def terminal_wins(s):
        return BASE.rows(p for p in game.legal(s) if not game.legal(s | {p}))
    for z in demands:
        neighbors = []
        fallback_neighbors = []
        for j, ell in enumerate(labels):
            carriers = [a for a in sorted(state) if game.collinear(z, ell, a)]
            if not carriers:
                continue
            common = sorted(game.legal(state | {ell}) & game.legal(target | {z}))
            replies = []
            fallback_replies = []
            for r in common:
                old_target, new_target = state | {ell, r}, target | {z, r}
                left, right = path(old_target), quartet(new_target)
                terminal = terminal_pair(old_target)
                comparisons.append({"defect": list(z), "label": list(ell), "reply": list(r),
                                    "old_path": left is not None, "new_quartet": right is not None,
                                    "old_terminal_pair": terminal is not None,
                                    "old_terminal_winning_moves": terminal_wins(old_target)})
                if terminal is not None and right is not None:
                    witness = {"defect": list(z), "label": list(ell), "reply": list(r),
                               "ancestral_carriers": BASE.rows(carriers), "old_packet": terminal,
                               "new_packet": right, "old_terminal_lengths": terminal_lengths(game, old_target),
                               "new_terminal_lengths": terminal_lengths(game, new_target)}
                    assert witness["old_terminal_lengths"] == {"2": 2 * len(terminal["compatible_pairs"])}
                    assert witness["new_terminal_lengths"] == {"4": 24}
                    fallback_accepted.append(witness)
                    fallback_replies.append(r)
                if left is None or right is None:
                    continue
                witness = {"defect": list(z), "label": list(ell), "reply": list(r),
                           "ancestral_carriers": BASE.rows(carriers), "old_packet": left,
                           "new_packet": right, "old_terminal_lengths": terminal_lengths(game, old_target),
                           "new_terminal_lengths": terminal_lengths(game, new_target)}
                assert witness["old_terminal_lengths"] == {"2": 6}
                assert witness["new_terminal_lengths"] == {"4": 24}
                accepted.append(witness)
                replies.append(r)
            if replies:
                neighbors.append(j)
            if fallback_replies:
                fallback_neighbors.append(j)
        rows.append(neighbors)
        fallback_rows.append(fallback_neighbors)
    matching = BASE.REPLAY.maximum_matching(rows, len(labels))
    deficient, neighborhood = BASE.REPLAY.deficient_set(rows, len(labels))
    chosen = [next(w for w in accepted if w["defect"] == list(demands[i]) and w["label"] == list(labels[j]))
              for i, j in enumerate(matching) if j >= 0]
    fallback_matching = BASE.REPLAY.maximum_matching(fallback_rows, len(labels))
    fallback_deficient, fallback_neighborhood = BASE.REPLAY.deficient_set(fallback_rows, len(labels))
    fallback_chosen = [next(w for w in fallback_accepted if w["defect"] == list(demands[i]) and w["label"] == list(labels[j]))
                       for i, j in enumerate(fallback_matching) if j >= 0]
    pencil_rows, pencil_witnesses = [], []
    for z in demands:
        neighbors = []
        for j, ell in enumerate(labels):
            carriers = [a for a in sorted(state) if game.collinear(z, ell, a)]
            if not carriers:
                continue
            old_responses = [r for r in sorted(game.legal(state | {ell})) if terminal_pair(state | {ell, r}) is not None]
            new_responses = [r for r in sorted(game.legal(target | {z})) if quartet(target | {z, r}) is not None]
            choices = [(r != new_r, a, r, new_r) for a in carriers for r in old_responses for new_r in new_responses
                       if r == new_r or game.collinear(a, r, new_r)]
            if not choices:
                continue
            changed, carrier, old_r, new_r = min(choices)
            old_target, new_target = state | {ell, old_r}, target | {z, new_r}
            pencil_witnesses.append({"defect": list(z), "label": list(ell), "carrier": list(carrier),
                                     "old_reply": list(old_r), "new_reply": list(new_r), "changed": changed,
                                     "old_packet": terminal_pair(old_target), "new_packet": quartet(new_target),
                                     "old_terminal_lengths": terminal_lengths(game, old_target),
                                     "new_terminal_lengths": terminal_lengths(game, new_target)})
            neighbors.append(j)
        pencil_rows.append(neighbors)
    pencil_matching = BASE.REPLAY.maximum_matching(pencil_rows, len(labels))
    pencil_chosen = [next(w for w in pencil_witnesses if w["defect"] == list(demands[i]) and w["label"] == list(labels[j]))
                     for i, j in enumerate(pencil_matching) if j >= 0]
    pencil_deficient, pencil_neighborhood = BASE.REPLAY.deficient_set(pencil_rows, len(labels))
    return {"exchange": exchange, "old_defects": BASE.rows(old), "half_defects": BASE.rows(mid),
            "next_defects": BASE.rows(after), "whole_exchange_births": BASE.rows(demands),
            "carried_first_half_births": BASE.rows((after & mid) - old),
            "consumed_labels": BASE.rows(labels), "omega": [game.omega(s) for s in (state, half, target)],
            "comparisons": comparisons, "accepted_packets": accepted, "graph": rows,
            "matching": chosen, "saturates": len(chosen) == len(demands),
            "deficient_set": [list(demands[i]) for i in deficient],
            "deficient_neighborhood": [list(labels[j]) for j in neighborhood],
            "terminal_pair_fallback": {"graph": fallback_rows, "accepted_packets": fallback_accepted,
                                       "matching": fallback_chosen,
                                       "saturates": len(fallback_chosen) == len(demands),
                                       "deficient_set": [list(demands[i]) for i in fallback_deficient],
                                       "deficient_neighborhood": [list(labels[j]) for j in fallback_neighborhood]},
            "unchanged_reuse_classification": {
                "complete": all(r["new_quartet"] and (r["old_terminal_pair"] or r["old_terminal_winning_moves"])
                                for r in comparisons),
                "old_terminal_pair_comparisons": sum(r["old_terminal_pair"] for r in comparisons),
                "old_immediate_loss_comparisons": sum(bool(r["old_terminal_winning_moves"]) for r in comparisons)},
            "pencil_motion": {"graph": pencil_rows, "edge_witnesses": pencil_witnesses,
                              "matching": pencil_chosen, "saturates": len(pencil_chosen) == len(demands),
                              "deficient_set": [list(demands[i]) for i in pencil_deficient],
                              "deficient_neighborhood": [list(labels[j]) for j in pencil_neighborhood]}}


def independent_check(compiled):
    boundary = BASE.SOURCE.SmallBoundaryGame(13)
    kernel, game = boundary.kernel, boundary.game
    bits = BASE.SOURCE.KERNEL.GEOMETRY.bits
    mask = lambda points: sum(1 << (x * 13 + y) for x, y in points)
    row = compiled["exchange"]
    state = mask(row["state"])
    target = state | mask([row["opponent"], row["reply"]])
    for s, key in ((state, "old_defects"), (target, "next_defects")):
        assert boundary.cells(sum(1 << i for i in boundary.defects(s))) == compiled[key]
    old, after = boundary.defects(state), boundary.defects(target)
    assert boundary.cells(sum(1 << i for i in after - old)) == compiled["whole_exchange_births"]
    assert boundary.cells(sum(1 << i for i in old - after)) == compiled["consumed_labels"]
    collinear = lambda a, b, c: ((b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])) % 13 == 0
    selected = [game.cell_tuple(i) for i in bits(state)]

    @lru_cache(maxsize=None)
    def old_guard(s):
        cells, adjacency = COPYCAT.conflict_graph(kernel, s)
        compatible = tuple(((1 << len(cells)) - 1) & ~(v | (1 << i)) for i, v in enumerate(adjacency))
        return bool(cells) and all(compatible) and not any(
            compatible[i] & compatible[j] for i in range(len(cells)) for j in bits(compatible[i]))

    @lru_cache(maxsize=None)
    def new_guard(s):
        cells, adjacency = COPYCAT.conflict_graph(kernel, s)
        if len(cells) != 4 or any(adjacency):
            return False
        current = s
        for p in cells:
            if not game.legal_mask(current) & (1 << p):
                return False
            current |= 1 << p
        return True

    expected_comparisons = set()
    expected_pencil = []
    for z in sorted(after - old):
        neighbors = []
        new_replies = [r for r in bits(game.legal_mask(target | (1 << z)))
                       if new_guard(target | (1 << z) | (1 << r))]
        for j, ell in enumerate(sorted(old - after)):
            carriers = [a for a in selected if collinear(a, game.cell_tuple(z), game.cell_tuple(ell))]
            if not carriers:
                continue
            common = game.legal_mask(state | (1 << ell)) & game.legal_mask(target | (1 << z))
            expected_comparisons.update((game.cell_tuple(z), game.cell_tuple(ell), game.cell_tuple(r)) for r in bits(common))
            old_replies = [r for r in bits(game.legal_mask(state | (1 << ell)))
                           if old_guard(state | (1 << ell) | (1 << r))]
            if any(r == s or collinear(a, game.cell_tuple(r), game.cell_tuple(s))
                   for a in carriers for r in old_replies for s in new_replies):
                neighbors.append(j)
        expected_pencil.append(neighbors)
    actual_comparisons = {(tuple(r["defect"]), tuple(r["label"]), tuple(r["reply"])) for r in compiled["comparisons"]}
    assert actual_comparisons == expected_comparisons
    assert len(actual_comparisons) == len(compiled["comparisons"])
    assert expected_pencil == compiled["pencil_motion"]["graph"]
    for comparison in compiled["comparisons"]:
        r, ell, z = (mask([comparison[k]]) for k in ("reply", "label", "defect"))
        old_target, new_target = state | ell | r, target | z | r
        cells, adjacency = COPYCAT.conflict_graph(kernel, old_target)
        is_path = len(cells) == 4 and sorted(a.bit_count() for a in adjacency) == [1, 1, 2, 2]
        compatible = tuple(((1 << len(cells)) - 1) & ~(row | (1 << i)) for i, row in enumerate(adjacency))
        is_terminal_pair = bool(cells) and all(compatible) and not any(
            compatible[i] & compatible[j] for i in range(len(cells)) for j in bits(compatible[i]))
        cells, adjacency = COPYCAT.conflict_graph(kernel, new_target)
        is_quartet = len(cells) == 4 and not any(adjacency)
        if is_quartet:
            current = new_target
            for p in cells:
                if not game.legal_mask(current) & (1 << p):
                    is_quartet = False
                    break
                current |= 1 << p
        assert is_path == comparison["old_path"]
        assert is_quartet == comparison["new_quartet"]
        assert is_terminal_pair == comparison["old_terminal_pair"]
        old_wins = [p for p in bits(game.legal_mask(old_target)) if not game.legal_mask(old_target | (1 << p))]
        assert boundary.cells(sum(1 << p for p in old_wins)) == comparison["old_terminal_winning_moves"]

    def terminal_counts(s):
        counts = Counter()
        stack = [(s, 0)]
        while stack:
            current, depth = stack.pop()
            legal = game.legal_mask(current)
            if not legal:
                counts[str(depth)] += 1
            else:
                assert depth < 4
                stack.extend((current | (1 << p), depth + 1) for p in bits(legal))
        return dict(counts)

    for witness in compiled["accepted_packets"] + compiled["terminal_pair_fallback"]["accepted_packets"]:
        r, ell, z = (mask([witness[k]]) for k in ("reply", "label", "defect"))
        assert terminal_counts(state | ell | r) == witness["old_terminal_lengths"]
        assert terminal_counts(target | z | r) == witness["new_terminal_lengths"]
    for witness in compiled["pencil_motion"]["edge_witnesses"]:
        old_r, new_r, ell, z = (mask([witness[k]]) for k in ("old_reply", "new_reply", "label", "defect"))
        assert old_r & game.legal_mask(state | ell)
        assert new_r & game.legal_mask(target | z)
        assert terminal_counts(state | ell | old_r) == witness["old_terminal_lengths"]
        assert terminal_counts(target | z | new_r) == witness["new_terminal_lengths"]
        a, r, s = (tuple(witness[k]) for k in ("carrier", "old_reply", "new_reply"))
        assert a in BASE.points(row["state"])
        assert collinear(a, tuple(witness["defect"]), tuple(witness["label"]))
        assert witness["changed"] == (r != s)
        if r != s:
            assert collinear(a, r, s)
            assert not collinear(a, tuple(witness["defect"]), r)
    assert len({tuple(w["label"]) for w in compiled["matching"]}) == len(compiled["matching"])
    fallback = compiled["terminal_pair_fallback"]
    assert len({tuple(w["label"]) for w in fallback["matching"]}) == len(fallback["matching"])
    if compiled["deficient_set"]:
        assert len(compiled["deficient_neighborhood"]) < len(compiled["deficient_set"])
    if fallback["deficient_set"]:
        assert len(fallback["deficient_neighborhood"]) < len(fallback["deficient_set"])
    pencil = compiled["pencil_motion"]
    assert len({tuple(w["label"]) for w in pencil["matching"]}) == len(pencil["matching"])
    if pencil["deficient_set"]:
        assert len(pencil["deficient_neighborhood"]) < len(pencil["deficient_set"])
    return {"comparisons": len(compiled["comparisons"]), "packets": len(compiled["accepted_packets"]),
            "fallback_packets": len(fallback["accepted_packets"]), "pencil_edges": len(pencil["edge_witnesses"])}


def generate():
    reference = json.loads(REFERENCE.read_text())
    exchange, counts, boundary = select_second(reference)
    original = compile_exchange(reference["exchange"])
    second = compile_exchange(exchange)
    third_exchange, third_counts, third_boundary = select_second(
        reference, seed=98508031, extra_profiles=((second["omega"][0], len(second["old_defects"])),))
    third = compile_exchange(third_exchange)
    mask = lambda points: sum(1 << (x * 13 + y) for x, y in points)
    certificates, checked_nodes = {}, {}
    for key, ex, b in (("second", exchange, boundary), ("third", third_exchange, third_boundary)):
        state = mask(ex["state"])
        target = state | mask([ex["opponent"], ex["reply"]])
        nodes = {json.dumps(r["state"]): r for s in (state, target) for r in BASE.response_certificate(b, s)}
        certificates[key] = sorted(nodes.values(), key=lambda r: r["state"])
        checked_nodes[key] = BASE.verify_certificate(ex, certificates[key])
    checks = {"reference": independent_check(original), "second": independent_check(second),
              "third": independent_check(third)}
    return {"schema": "cap-incidence-packet/v1", "rule": RULE, "terminal_pair_fallback_rule": TERMINAL_RULE,
            "pencil_motion_rule": PENCIL_RULE,
            "runtime": {"python": sys.version.split()[0], "implementation": sys.implementation.name},
            "reference_sha256": BASE.digest(REFERENCE),
            "selection": {"states": 16, "seed": 98508030,
                          "excluded_root_profile": [reference["trace"]["omega"][0], len(reference["trace"]["old_defects"])],
                          "rule": "smallest integer old-labelled certified exchange with a whole-exchange birth and a different root overload/defect-count profile",
                          "counts": counts},
            "third_selection": {"states": 16, "seed": 98508031,
                                "excluded_root_profiles": [[90, 30], [second["omega"][0], len(second["old_defects"])]],
                                "rule": "same integer selection rule, new seed, excluding both earlier root profiles; fixed fallback held out from selection",
                                "counts": third_counts},
            "reference": original, "second": second, "third": third, "survivor_certificates": certificates,
            "checked_survivor_nodes": checked_nodes, "independent_checks": checks,
            "source_files": BASE.dependencies()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if args.write and args.check:
        parser.error("choose --write or --check")
    if args.write:
        document = generate()
        OUTPUT.write_text(json.dumps(document, sort_keys=True, separators=(",", ":")) + "\n")
    else:
        document = json.loads(OUTPUT.read_text())
        assert document["rule"] == RULE
        assert document["terminal_pair_fallback_rule"] == TERMINAL_RULE
        assert document["pencil_motion_rule"] == PENCIL_RULE
        assert BASE.digest(REFERENCE) == document["reference_sha256"]
        for name, entry in document["source_files"].items():
            path = ROOT / name
            assert BASE.digest(path) == entry["sha256"] and path.stat().st_size == entry["bytes"], name
        for key in ("reference", "second", "third"):
            assert compile_exchange(document[key]["exchange"]) == document[key]
            assert independent_check(document[key]) == document["independent_checks"][key]
        for key in ("second", "third"):
            assert BASE.verify_certificate(document[key]["exchange"], document["survivor_certificates"][key]) == document["checked_survivor_nodes"][key]
    print(json.dumps({key: {"exchange": document[key]["exchange"], "omega": document[key]["omega"],
                           "births": document[key]["whole_exchange_births"], "packets": len(document[key]["accepted_packets"]),
                           "matched": len(document[key]["matching"]), "saturates": document[key]["saturates"],
                           "deficient_set": document[key]["deficient_set"],
                           "fallback_packets": len(document[key]["terminal_pair_fallback"]["accepted_packets"]),
                           "fallback_saturates": document[key]["terminal_pair_fallback"]["saturates"],
                           "pencil_edges": len(document[key]["pencil_motion"]["edge_witnesses"]),
                           "pencil_saturates": document[key]["pencil_motion"]["saturates"]}
                      for key in ("reference", "second", "third")}, sort_keys=True))


if __name__ == "__main__":
    main()
