from itertools import product
from sage.all import GF
PRIME = 257
def marked_permutations():
    labels = (5, 0, 1, 4, 2, 3)
    permutations = set()
    for a, b, c, d in product(range(5), repeat=4):
        if (a*d-b*c) % 5 != 1:
            continue
        images = []
        for x in labels:
            n, den = (a, c) if x == 5 else (a*x+b, c*x+d)
            images.append(labels.index(n*pow(den, -1, 5) % 5 if den % 5 else 5))
        permutations.add(tuple(images))
    assert len(permutations) == 60
    return sorted(permutations)


GROUP = marked_permutations()
def frobenius_matrix(basis):
    minor = basis.matrix_from_columns(basis.pivots())
    return (minor.apply_map(lambda x:x**PRIME)*minor.inverse()).change_ring(GF(PRIME))
