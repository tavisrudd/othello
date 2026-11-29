"""Compare concurrent disjoint chords with archived on-conic game values."""

from collections import Counter
from itertools import combinations
import json
from math import comb
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "rust/scripts"))
from a5_stab import act, mats
from c496_escape_family_character_probe import load_buckets


def cross(a, b):
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def on_conic(t, q):
    return (0, 0, 1) if t == q else (1, t, t * t % q)


def chord_count(params, q):
    """Count the 15 perfect matchings whose three projective lines concur."""
    pts = [on_conic(t, q) for t in params]
    count = 0
    for j in range(1, 6):
        first = cross(pts[0], pts[j])
        rest = [p for i, p in enumerate(pts) if i not in (0, j)]
        for k in range(1, 4):
            center = cross(first, cross(rest[0], rest[k]))
            third = cross(*(p for i, p in enumerate(rest) if i not in (0, k)))
            count += sum(a * b for a, b in zip(center, third)) % q == 0
    return count


def legal_off_conic(params, q):
    secants = [
        cross(on_conic(a, q), on_conic(b, q)) for a, b in combinations(params, 2)
    ]
    # The only omitted projective point (0,0,1) lies on the conic.
    affine = [(1, x, y) for x in range(q) for y in range(q) if y != x * x % q]
    infinity = [(0, 1, y) for y in range(q)]
    return sum(
        all((a * x + b * y + c * z) % q for a, b, c in secants)
        for x, y, z in affine + infinity
    )


def field(q):
    # The integer q represents infinity in the imported projective-line action.
    group = [tuple(act(m, x, q) for x in range(q + 1)) for m in mats(q)]
    assert len(set(group)) == q * (q * q - 1)
    extensions = {}
    buckets = []
    for t4, value in load_buckets(q):
        six = (0, q, *t4)
        centers = chord_count(six, q)
        outside = legal_off_conic(six, q)
        assert outside == q * q - 15 * q + 60 - centers
        involutions = 0
        original = set(six)
        for perm in group:
            image = frozenset(perm[x] for x in six)
            if image == original and all(
                perm[x] != x and perm[perm[x]] == x for x in six
            ):
                involutions += 1
            if 0 in image and q in image:
                key = tuple(sorted(image - {0, q}))
                assert extensions.setdefault(key, (value, centers)) == (value, centers)
        assert centers == involutions
        buckets.append(
            {
                "t4": list(t4),
                "value": value,
                "concurrent_matchings": centers,
                "legal_off_conic": outside,
            }
        )
    assert len(extensions) == comb(q - 1, 4)
    for key, (_, expected) in extensions.items():
        assert chord_count((0, q, *key), q) == expected

    coverage = Counter()
    examples = {}
    for triple in combinations(range(1, q), 3):
        menu = [
            (x, *extensions[tuple(sorted((*triple, x)))])
            for x in range(1, q)
            if x not in triple
        ]
        winners = [(x, count) for x, value, count in menu if value == "P"]
        assert winners
        ordinary = any(count == 0 for _, count in winners)
        concurrent = any(count > 0 for _, count in winners)
        kind = (
            "both"
            if ordinary and concurrent
            else ("ordinary_only" if ordinary else "concurrent_only")
        )
        coverage[kind] += 1
        if kind not in examples or len(winners) < len(examples[kind]["winners"]):
            examples[kind] = {"t3": list(triple), "winners": winners, "menu": menu}
    return {
        "q": q,
        "buckets": buckets,
        "anchored_triples": dict(coverage),
        "examples": examples,
    }


if __name__ == "__main__":
    contents = (
        json.dumps([field(q) for q in (11, 13, 17, 19)], sort_keys=True, indent=1)
        + "\n"
    )
    output = Path(__file__).with_name("conic-entry.json")
    if sys.argv[1:] == ["--check"]:
        if contents != output.read_text():
            raise SystemExit("conic-entry certificate differs")
    elif sys.argv[1:] == ["--write"]:
        output.write_text(contents)
    else:
        raise SystemExit("pass --check or --write")
