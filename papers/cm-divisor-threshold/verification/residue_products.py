"""Build signed divisor-product matrices for the sextic residue algebras."""
from collections import defaultdict
from itertools import combinations, product
import json
from pathlib import Path
import subprocess
import sys
import tempfile


PROFILES = (
    (4,), (3, 1), (2, 2), (2, 1, 1), (1, 1, 1, 1),
    (6,), (5, 1), (4, 2), (3, 3), (4, 1, 1), (3, 2, 1),
    (2, 2, 2), (3, 1, 1, 1), (2, 2, 1, 1), (2, 1, 1, 1, 1),
    (1, 1, 1, 1, 1, 1),
)

# Each triple gives (length, conjugate component, sign on the uniformizer).
# Components use the same index for the uniformizer and its conjugate.
MODELS = {
    "quadratic-split-linear-split": ((2, 1, 1), (2, 0, 1), (1, 3, 1), (1, 2, 1)),
    "quadratic-ramified-linear-split": ((4, 0, -1), (1, 2, 1), (1, 1, 1)),
    "quadratic-split-linear-ramified": ((2, 1, 1), (2, 0, 1), (2, 2, -1)),
    "quadratic-ramified-linear-ramified": ((4, 0, -1), (2, 1, -1)),
    "cubic-real-split": ((3, 1, 1), (3, 0, 1)),
    "cubic-real-ramified": ((6, 0, -1),),
}


def hodge_rank(profile):
    weights = ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))
    choices = [
        [tuple(map(sum, zip(*word))) for word in combinations(weights, degree)]
        for degree in profile
    ]
    return sum(all(sum(axis) == 0 for axis in zip(*word)) for word in product(*choices))


def divisor_forms(model, factors):
    basis = [(c, exponent) for c, (length, _, _) in enumerate(model) for exponent in range(length)]
    dual_index = {letter: i for i, letter in enumerate(basis)}
    size = len(basis)

    # For the regular representation, the coefficient at (c,a+b) in
    # x times conjugate(y) is sign(c of y)^b when the two inputs meet.
    def evaluate(left, right):
        component, a = basis[left]
        other, b = basis[right]
        length, conjugate, sign = model[other]
        if component == conjugate and a + b < length:
            return dual_index[component, a + b], sign**b
        return None

    for i in range(factors):
        for j in range(i, factors):
            coefficients = [defaultdict(int) for _ in basis]
            for a, b in product(range(size), repeat=2):
                if i == j and a >= b:
                    continue
                entry = evaluate(a, b)
                if entry is not None:
                    index, sign = entry
                    coefficients[index][(i * size + a, j * size + b)] = sign
            if i == j:
                pure = []
                for index, (component, power) in enumerate(basis):
                    _, conjugate, sign = model[component]
                    other = dual_index[conjugate, power]
                    if other == index and sign**power == -1:
                        pure.append(coefficients[index])
                    elif index < other:
                        form = coefficients[index].copy()
                        for edge, value in coefficients[other].items():
                            form[edge] -= sign**power * value
                        pure.append(form)
                coefficients = pure
            degrees = tuple(int(k == i) + int(k == j) for k in range(factors))
            for form in coefficients:
                if form:
                    yield degrees, form


def add_edge(word, a, b):
    """Insert the oriented edge into an exterior basis word."""
    if a in word or b in word:
        return None
    inversions = sum((x > a) + (x > b) for x in word)
    return tuple(sorted(word + (a, b))), (-1) ** inversions


def multiply(column, form):
    output = defaultdict(int)
    for word, coefficient in column.items():
        for (a, b), value in form.items():
            entry = add_edge(word, a, b)
            if entry is not None:
                expanded_word, sign = entry
                output[expanded_word] += sign * value * coefficient
    return {word: value for word, value in output.items() if value}


def matrix_blocks(model, profile):
    forms = list(divisor_forms(model, len(profile)))
    basis = [(c, exponent) for c, (length, _, _) in enumerate(model) for exponent in range(length)]
    component_count = len(model)
    real_components = [min(c, block[1]) for c, block in enumerate(model)]
    size = len(basis)
    blocks = defaultdict(list)

    def grade(word):
        component_degrees = [0] * (len(profile) * component_count)
        place_exponents = [0] * component_count
        for letter in word:
            factor, letter = divmod(letter, size)
            component, exponent = basis[letter]
            component_degrees[factor * component_count + component] += 1
            place_exponents[real_components[component]] += exponent
        return tuple(component_degrees + place_exponents)

    def visit(start, degrees, column, left):
        if left == 0:
            first, *other = column
            key = grade(first)
            if any(grade(word) != key for word in other):
                raise ValueError("a divisor-product column crosses grade blocks")
            blocks[key].append(column)
            return
        for index in range(start, len(forms)):
            form_degrees, form = forms[index]
            rest = tuple(a - b for a, b in zip(degrees, form_degrees))
            if min(rest) < 0:
                continue
            expanded = multiply(column, form)
            if expanded:
                visit(index, rest, expanded, left - 1)

    visit(0, profile, {(): 1}, sum(profile) // 2)
    return blocks


def residue_certificate():
    """Sum ranks across the independent blocks using exact integer minors."""
    here = Path(__file__).resolve().parent
    with tempfile.TemporaryFile(mode="w+") as commands:
        commands.write('read("residue_rank.gp");\n')
        cases = 0
        for name, model in MODELS.items():
            for profile in PROFILES:
                blocks = matrix_blocks(model, profile)
                target = hodge_rank(profile)
                commands.write(f'beginProfile("{name}",{list(profile)},{target});\n')
                for key in sorted(blocks):
                    columns = blocks[key]
                    rows = sorted(set().union(*columns))
                    entries = [[column.get(row, 0) for row in rows] for column in columns]
                    commands.write(f'checkBlock({entries});\n')
                commands.write("endProfile();\n")
                cases += 1
        commands.write("quit;\n")
        commands.seek(0)
        replay = subprocess.run(
            ["gp", "-fq", "-s", "1G"], stdin=commands, capture_output=True, cwd=here, check=True,
        )
    if replay.stderr:
        raise SystemExit(replay.stderr.decode())
    results = [json.loads(line) for line in replay.stdout.splitlines()]
    if len(results) != cases:
        raise SystemExit(f"expected {cases} rank records, got {len(results)}")
    return results


if __name__ == "__main__":
    if len(sys.argv) != 1:
        raise SystemExit("usage: python3 residue_products.py")
    for result in residue_certificate():
        print(json.dumps(result, sort_keys=True, separators=(",", ":")))
