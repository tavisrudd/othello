"""Exact short-Weierstrass traces and the four Lefschetz line counts."""

CLASSES = (
    (0, 1, 3, 2, 5, 4),
    (0, 2, 4, 1, 5, 3),
    (0, 4, 5, 2, 3, 1),
    (1, 2, 0, 5, 3, 4),
)


def elliptic_traces(p, curves):
    """Count the two, one, or zero ordinates above each abscissa."""
    if p <= 3:
        raise ValueError("short Weierstrass traces require p > 3")
    ordinate_counts = [0] * p
    for y in range(p):
        ordinate_counts[y*y % p] += 1
    traces = {}
    for name, (a4, a6) in curves.items():
        if (4*a4**3 + 27*a6**2) % p == 0:
            raise ValueError(f"{name}: singular curve over F_{p}")
        traces[name] = p - sum(ordinate_counts[(x**3+a4*x+a6) % p] for x in range(p))
    return traces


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
