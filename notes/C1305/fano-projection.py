"""Check the fifth symmetric power projection at the marked Fermat cubic."""
from contextlib import redirect_stdout
from io import StringIO
from itertools import combinations
import json
from pathlib import Path
import runpy

from sage.all import CyclotomicField, identity_matrix, matrix, zero_matrix

if not __debug__:
    raise RuntimeError("run the verifier with assertions enabled")

# Reuse the marked induction model of the pencil from the August calculation.
model = Path(__file__).resolve().parents[1] / "2026-08-14-c914-a5-pencil-fermat-membership.py"
with redirect_stdout(StringIO()):
    marked = runpy.run_path(str(model))
K = CyclotomicField(3, "w")
w = K.gen()
identity = identity_matrix(K, 5)
triples = list(combinations(range(5), 3))
coefficients = dict.fromkeys(triples, K.zero())
seed = zero_matrix(K, 5)
seed[0, 1] = seed[1, 0] = 1
pairing = zero_matrix(K, 5)
group = []
for g in marked["A5"]:
    representation = zero_matrix(K, 5)
    images, factors = [], []
    for i, (j, phase) in sorted(marked["matrix"](g).items()):
        representation[j-1, i-1] = w**phase
        images.append(j-1)
        factors.append(w**phase)
    assert representation.det() == 1
    group.append((representation, images, factors))
    pairing += representation * seed * representation.transpose()
    target = tuple(sorted(images[:3]))
    coefficients[target] += factors[0]*factors[1]*factors[2]

pairing /= pairing[0, 1]
first = coefficients[triples[0]]
coefficients = {S: v/first for S, v in coefficients.items()}
assert pairing.is_symmetric() and pairing.is_invertible()
assert all((pairing[i, j] == 0) == (i == j) for i in range(5) for j in range(5))
assert all(v != 0 for v in coefficients.values())

# Fassina's sorted shuffle sends the squarefree triple S to the three dual
# basis vectors on S wedged with the two primal vectors on its complement.
# In the identified W, take their actual five-column determinant.
projection = {}
for S in triples:
    complement = tuple(i for i in range(5) if i not in S)
    shuffle = S + complement
    sign = (-1)**sum(i > j for i, j in combinations(shuffle, 2))
    cols = [pairing.column(i) for i in S] + [identity.column(i) for i in complement]
    projection[S] = sign*matrix(K, cols).transpose().det()
    assert projection[S] == pairing.matrix_from_rows_and_columns(S, S).det()

for representation, images, factors in group:
    assert representation * pairing * representation.transpose() == pairing
    for i, j, k in triples:
        S = (i, j, k)
        target = tuple(sorted(images[h] for h in S))
        multiplier = factors[i]*factors[j]*factors[k]
        assert coefficients[S]*multiplier == coefficients[target]
        assert multiplier*projection[target] == projection[S]

terms = [coefficients[S]*projection[S] for S in triples]
assert all(value == terms[0] != 0 for value in terms)
print(json.dumps({"group_order": len(group), "number_of_triples": len(triples),
                  "contribution_per_triple": str(terms[0]),
                  "normalized_projection": str(sum(terms)),
                  "normalization": "B12 = 1, cubic coefficient of x1*x2*x3 = 1"}, indent=2))
