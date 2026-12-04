"""Check the four-coordinate fibre counts and the degrees used to choose the anchors."""
import importlib.util
import itertools
import math
from pathlib import Path

here = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("tangent", here.parent / "mixed-sum/tangent-replay.py")
tangent = importlib.util.module_from_spec(spec)
spec.loader.exec_module(tangent)
signs = list(itertools.product((-1, 1), repeat=4))
gram = [[1 + int(i == j) for j in range(4)] for i in range(4)]
twisted = [[[s[i]*s[j]*gram[i][j] for j in range(4)] for i in range(4)] for s in signs]
assert tangent.native_ranks(twisted, 23, tangent.DEFAULT_LIB) == [4]*16
for name, left, right in (("BB", 2, 2), ("AB", 6, 2), ("AA", 6, 6)):
    degrees = set()
    for s, other in zip(signs, twisted, strict=True):
        # Multilinearity in rows extracts the u^2 v^2 coefficient.
        coefficient = sum(tangent.exterior_coefficient([gram[i] if i in rows else other[i] for i in range(4)])
                          for rows in itertools.combinations(range(4), 2))
        assert coefficient == 62 - 2*sum(s)**2
        degrees.add(left**2 * right**2 * coefficient)
    print(name, "four-coordinate fibre counts", sorted(degrees))
primes = (100003, 100019, 100043, 100049, 100057)
assert all(all(q % d for d in range(2, math.isqrt(q)+1)) for q in primes)
assert min(primes) > 6**4*62
print("anchor degrees", *primes)
