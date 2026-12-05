"""Independent word evaluation of the pinned quadratic association over F_7."""

from functools import lru_cache
from itertools import combinations


PRIME = 7
FRAME = ((1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 1))
BALANCED_WORDS = tuple(
    (left, tuple(i for i in range(10) if i not in left))
    for left in combinations(range(10), 5)
)


@lru_cache(maxsize=4096)
def determinant(rows):
    """Five-by-five Gaussian elimination over the coefficient field."""
    matrix = [list(row) for row in rows]
    value = 1
    for col in range(5):
        pivot = next((i for i in range(col, 5) if matrix[i][col] % PRIME), None)
        if pivot is None:
            return 0
        if pivot != col:
            matrix[pivot], matrix[col] = matrix[col], matrix[pivot]
            value = -value
        lead = matrix[col][col] % PRIME
        value = value * lead % PRIME
        inverse = pow(lead, -1, PRIME)
        for row in range(col + 1, 5):
            multiple = matrix[row][col] * inverse % PRIME
            if multiple:
                for j in range(col + 1, 5):
                    matrix[row][j] = (matrix[row][j] - multiple * matrix[col][j]) % PRIME
    return value


def rank(vectors):
    echelon = {}
    for vector in vectors:
        row = list(vector)
        for col, value in enumerate(row):
            if not value:
                continue
            if col not in echelon:
                inverse = pow(value, -1, PRIME)
                echelon[col] = [entry * inverse % PRIME for entry in row]
                break
            row[col:] = [(x - value * y) % PRIME
                         for x, y in zip(row[col:], echelon[col][col:])]
    return len(echelon)


def tensor(v, eta):
    return tuple(tuple(a * b % PRIME for a in v) for b in eta)


def add(x, y):
    return tuple(tuple((a + b) % PRIME for a, b in zip(s, t))
                 for s, t in zip(x, y))


def words(x):
    # x records the first four pin rows; use the shear to zero the last two.
    rows = [f + (0, 0) for f in FRAME]
    rows.extend(s + (1, t) for t, s in enumerate(x + ((0, 0, 0),) * 2))
    # Each balanced word has one constant Laplace sign. Omitting that
    # common coordinate sign preserves all zeros, sums, and matrix ranks.
    return tuple(
        determinant(tuple(rows[i] for i in left))
        * determinant(tuple(rows[i] for i in right)) % PRIME
        for left, right in BALANCED_WORDS
    )


def check():
    units = tuple(tuple(int(i == j) for i in range(4)) for j in range(4))
    grid = tuple(tensor(f, g) for f in FRAME[:3] for g in units)
    isolated_gale = tensor((1, 1, 0), units[0])
    isolated_frame = tensor(FRAME[0], (1, 1, 0, 0))
    if any(any(words(point)) for point in (*grid, isolated_gale, isolated_frame)):
        raise ValueError("a designated base point has a nonzero determinant word")

    # At base points b and x the differential dq_b(x) equals q(b+x).
    grid_images = [[words(add(b, x)) for x in grid] for b in grid]
    tangent_ranks = [rank(words(add(b, x)) for x in grid)
                     for b in (isolated_gale, isolated_frame)]
    grid_ranks = [rank(image) for image in grid_images]
    combined = rank(row for image in grid_images for row in image)
    if tangent_ranks != [9, 8] or grid_ranks != [6] * 12 or combined != 26:
        raise ValueError("direct association tangent rank mismatch")
    return {
        "prime": PRIME,
        "pin_slopes": list(range(6)),
        "balanced_words": len(BALANCED_WORDS),
        "gale_only_rank": tangent_ranks[0],
        "frame_only_rank": tangent_ranks[1],
        "grid_ranks": grid_ranks,
        "combined_grid_rank": combined,
    }
