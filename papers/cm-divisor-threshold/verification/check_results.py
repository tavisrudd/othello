"""Check the finite assertions about the fourteen fields against the output tables."""

from collections import Counter
from functools import cache
from itertools import combinations
import json
from pathlib import Path


def read(name):
    return json.loads(Path(name).read_text())


def require(condition, message):
    if not condition:
        raise ValueError(message)


def partitions(total, maximum=None):
    if total == 0:
        yield ()
        return
    for part in range(1, min(maximum or total, total) + 1):
        for rest in partitions(total - part, part):
            yield (part,) + rest


@cache
def weight_rank(profile):
    weights = [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]
    counts = {(0, 0, 0): 1}
    for degree in profile:
        updated = Counter()
        for choice in combinations(weights, degree):
            shift = tuple(map(sum, zip(*choice)))
            for weight, count in counts.items():
                updated[tuple(a + b for a, b in zip(weight, shift))] += count
        counts = updated
    return counts[(0, 0, 0)]


def check_fields():
    fields = read("trace-ideal.json")["fields"]
    extra = {row["label"]: row for row in read("trace-ideal-four-factor.json")["fields"]}
    labels = {row["label"] for row in fields}
    require(len(labels) == len(fields) == 14 and labels == set(extra), "fourteen-field domain")
    # The field table documents the inputs independently of the result files.
    field_table = {}
    for line in Path("README.md").read_text().splitlines():
        if line.startswith("| ") and " | `" in line:
            label, polynomial, discriminant, _ = (part.strip() for part in line.strip("|").split("|"))
            field_table[label] = (polynomial.strip("`"), int(discriminant))
    require(labels == set(field_table), "published field labels")
    for row in fields + list(extra.values()):
        require((row["sextic"], row["real_disc"]) == field_table[row["label"]],
                f"{row['label']}: published defining polynomial or real discriminant")
    exact_profiles = set(partitions(4)) | {s for s in partitions(6) if len(s) <= 4}
    deficient = set()
    for field in fields:
        label = field["label"]
        dyadic = max(field["ramification_at_2"]) >= 2
        triadic = max(field["ramification_at_3"]) == 3
        if dyadic:
            deficient.add(label)
        rows = field["profiles"] + extra[label]["profiles"]
        require({tuple(r["profile"]) for r in rows} == exact_profiles
                and len(rows) == len(exact_profiles), label)
        for row in rows:
            shape = tuple(row["profile"])
            factors = row["nonunit_smith"]
            require(row["rank"] == weight_rank(shape), f"{label}, {shape}: rational rank")
            if sum(shape) == 4:
                count = {(4,): 1, (2, 2): 2}.get(shape, 0) if dyadic else 0
                require(factors == [2] * count, f"{label}, {shape}: quadratic index")
            else:
                odd = [v // (v & -v) for v in factors]
                expected = {(6,): 1, (3, 3): 2}.get(shape, 0) if triadic else 0
                require([v for v in odd if v != 1] == [3] * expected, f"{label}, {shape}: odd part")
            if shape == (3, 3):
                expected = [2] if max(field["ramification_at_2"]) == 3 else []
                require(row["nonunit_smith_with_graphs"] == expected, f"{label}: graph image")
            if label == "zeta7":
                require(not factors, f"{label}, {shape}: saturation")
    squares = [row for row in read("closeout.json")["hermitian"] if row["label"] in labels]
    require({row["label"] for row in squares} == deficient
            and all(row["divided_square_image_rank"] == 4 for row in squares), "divided squares")
    large = read("modular-ranks.json")["fields"]
    require({row["label"] for row in large} == {"zeta7", "zeta9", "disc148-sqrt-3"}, "large profiles")
    for field in large:
        required = {"zeta7": {7}, "zeta9": {3}, "disc148-sqrt-3": {2, 37}}[field["label"]]
        require(required <= set(field["primes"]), "missing ramified prime")
        profiles = {tuple(r["profile"]): r for r in field["profiles"]}
        for shape in [(2, 1, 1, 1, 1), (1,) * 6]:
            row = profiles[shape]
            rank = weight_rank(shape)
            require(row["hodge_rank"] == rank and row["ranks"] == [rank] * len(field["primes"]),
                    f"{field['label']}, {shape}: modular rank")
    print("Checked 196 exact field/profile pairs, divided squares, graphs and six large profiles.")


if __name__ == "__main__":
    check_fields()
