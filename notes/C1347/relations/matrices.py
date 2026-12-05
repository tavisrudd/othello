"""Build the full relation matrix and its six character quotients over F_7."""
from ast import literal_eval
from pathlib import Path
import sys

action, source = (Path(name) for name in sys.argv[1:])
action_lines = action.read_text().splitlines()
perm, = [literal_eval(s.removeprefix("permutation ")) for s in action_lines
         if s.startswith("permutation ")]
size = len(perm)
assert sorted(perm) == list(range(1, 808))
rows = []
for line in source.read_text().splitlines():
    if line.partition("=")[0].strip() != "rel":
        continue
    row = {}
    for factor in line.split("=", 1)[1].split():
        place, exponent = map(int, factor.split("^"))
        assert 1 <= place <= size and place not in row
        row[place] = exponent
    rows.append(row)
assert rows
orbits = []
seen = set()
for place in perm:
    if place in seen:
        continue
    cycle = []
    while place not in seen:
        cycle.append(place)
        seen.add(place)
        place = perm[place - 1]
    assert place == cycle[0] and 6 % len(cycle) == 0
    orbits.append(cycle)
print("full", len(rows), size)
for row in rows:
    print(*(row.get(place, 0) % 7 for place in range(1, size + 1)))
for unit in range(1, 7):
    coordinates = [c for c in orbits if pow(unit, len(c), 7) == 1]
    print(f"character-{unit}", len(rows), len(coordinates))
    expressions = [[(place, pow(unit, i, 7)) for i, place in enumerate(cycle)]
                   for cycle in coordinates]
    for row in rows:
        print(*(sum(row.get(place, 0) * mult for place, mult in expr) % 7
                for expr in expressions))
