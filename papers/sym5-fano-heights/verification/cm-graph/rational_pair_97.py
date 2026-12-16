import fixed_lines
from itertools import combinations



def batched_lines(coefficients):
    """Impose both tangent-plane equations on bounded batches of echelon bases."""
    for i, j in combinations(range(5), 2):
        first, second = [0]*5, [0]*5
        first[i], second[j] = 1, 1
        free = [h for h in range(i+1, 5) if h != j]
        a, da = fixed_lines.cubic_zeros(fixed_lines.chart_points(first, free), coefficients)
        b, db = fixed_lines.cubic_zeros(
            fixed_lines.chart_points(second, list(range(j+1, 5))), coefficients)
        for start in range(0, len(a), 64):
            block = a[start:start+64]
            zeros = ((da[start:start+64] @ b.T) % fixed_lines.PRIME == 0)
            zeros &= ((block @ db.T) % fixed_lines.PRIME == 0)
            for r, t in zip(*zeros.nonzero()):
                yield tuple(block[r].tolist()+b[t].tolist())
