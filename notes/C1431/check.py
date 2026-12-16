"""Replay C1431's finite group and polynomial identities using exact arithmetic."""
from fractions import Fraction
from itertools import product
import json
from pathlib import Path
import sys


def require(condition):
    if not condition:
        raise ValueError("C1431 identity failed")


def graph_fixed(matrix):
    # Entries of F4 are encoded as x + 2*y for x + y*omega.
    a, b, c, d = matrix
    times_omega = (0, 2, 3, 1)
    return all((c * x ^ d * times_omega[x]) ==
               times_omega[a * x ^ b * times_omega[x]] for x in range(4))


def certificate():
    sl = [(a, b, c, d) for a, b, c, d in product(range(6), repeat=4)
          if (a*d - b*c) % 6 == 1]
    level = [m for m in sl if m[2] % 3 == 0]
    good = [m for m in level if graph_fixed(tuple(x % 2 for x in m))]
    reductions = sorted({tuple(x % 2 for x in m) for m in good})
    require(reductions == [(0, 1, 1, 1), (1, 0, 0, 1), (1, 1, 1, 0)])
    require((len(sl), len(level), len(good)) == (144, 36, 18))

    def curve(z, dual=False):
        d = z - 5
        s = z + 27
        return (-27*d**2*s*(z + (243 if dual else 3)),
                54*d**3*s*(z*z - 486*z - 19683 if dual else z*z + 18*z - 27))

    # Clear z^6 in the twist identities. All z degrees are at most 12.
    for z in map(Fraction, range(6, 19)):
        w = 729/z
        D = 9*(5*z - 729)/(z*z*(z - 5))
        A, B = curve(z, True)
        require(curve(w) == (A*D**2, B*D**3))
        s = z + 27
        require(s*(z+3)**3 - 1728*z == (z*z+18*z-27)**2)
        A, B = curve(z)
        r = 3*(z-5)
        for u in range(5):
            x = r*(s+u)
            psi = 3*x**4 + 6*A*x*x + 12*B*x - A*A
            require(psi == 3*r**4*u*(u**3 + 4*s*(u*u + 36*u + 432)))
            require(4*s*(u*u + 36*u + 432)*27 == s*((u+36)**3 - u**3))
    return dict(schema=1, sl6=len(sl), line3=len(level), stabilizer=len(good),
                mod2=reductions, z_nodes=[6, 18], u_nodes=[0, 4])


data = json.dumps(certificate(), sort_keys=True, indent=2) + "\n"
if sys.argv[1:] == ["--check"]:
    require(Path(__file__).with_name("certificate.json").read_bytes() == data.encode())
elif sys.argv[1:]:
    raise SystemExit("usage: check.py [--check]")
else:
    print(data, end="")
