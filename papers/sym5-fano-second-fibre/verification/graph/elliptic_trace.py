CLASSES = (
    (0, 1, 3, 2, 5, 4),
    (0, 2, 4, 1, 5, 3),
    (0, 4, 5, 2, 3, 1),
    (1, 2, 0, 5, 3, 4),
)
def class_counts(p, trace):
    counts = []
    for permutation in CLASSES:
        chi = sum(permutation[i] == i for i in range(6)) - 1
        chi2 = sum(permutation[permutation[i]] == i for i in range(6)) - 1
        exterior_trace, remainder = divmod(
            trace**2 * chi**2 - (trace**2 - 2*p) * chi2, 2
        )
        if remainder:
            raise ArithmeticError("nonintegral exterior-square trace")
        count = 1 + p**2 - (1 + p) * trace * chi + exterior_trace
        counts.append({"permutation": list(permutation), "count": count})
    return counts


def root_coefficients(p, z):
    d = z - 5
    a4 = -27 * d**2 * (z + 3) * (z + 27)
    a6 = 54 * d**3 * (z + 27) * (z**2 + 18*z - 27)
    return a4 % p, a6 % p


def elliptic_traces(p, curves):
    """Direct character sums for the small prime used here."""
    assert p == 257
    result = {}
    for name, (a, b) in curves.items():
        assert (4*a**3 + 27*b**2) % p
        chars = (pow((x**3 + a*x + b) % p, (p-1)//2, p) for x in range(p))
        result[name] = -sum(-1 if h == p-1 else h for h in chars)
    return result
