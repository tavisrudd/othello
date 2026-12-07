"""The family isogeny phi_t: R_t -> E_t and the j-invariants J_3, J_1.

Run with no argument to print the result (canonical JSON) to stdout, or with
--check to compare a fresh computation with velu.json byte for byte.
Standard-library Python, exact integer arithmetic only.

Models (those of the manuscript), d = t - 5:
  R_t: y^2 = x^3 + A x + B,   A = -27 d^2 (t+3)(t+27),   B = 54 d^3 (t+27)(t^2+18t-27),
  E_t: y^2 = x^3 + A'x + B',  A' = -27 d^2 (t+27)(t+243), B' = 54 d^3 (t+27)(t^2-486t-19683).
With x0 = 3d(t+27), D = x - x0, v = 6 x0^2 + 2A and u = 4(x0^3 + A x0 + B)
(Velu's quantities for the subgroup {O, (x0, +-y0)}), the map
  phi_t(x, y) = (x + v/D + u/D^2,  y (1 - v/D^2 - 2u/D^3))
carries R_t to E_t.  This is the polynomial identity
  f(x) (D^3 - v D - 2u)^2 = X^3 + A' X D^4 + B' D^6,   X = x D^2 + v D + u,
in Z[x, t], with f(x) = x^3 + A x + B; its degree is at most 9 in x and at
most 18 in t, and it is checked on a grid of 13 x 40 integer points, which
proves it.  Consequences used in the manuscript: phi_t is a morphism of
elliptic curves sending the origin to the origin, hence a homomorphism; its
x-coordinate has degree three, so phi_t has degree three; its kernel is the
origin and the points with x = x0; and dX/Y = dx/y, since
dX/dx = 1 - v/D^2 - 2u/D^3 = Y/y.  The j-invariant identities
  1728 * 4A^3 * t = (t+27)(t+3)^3 (4A^3 + 27B^2),
  1728 * 4A'^3 * t^3 = (t+27)(t+243)^3 (4A'^3 + 27B'^2),
of degree at most 16 in t, are checked at 40 integers t, as is the
discriminant 4A^3 + 27B^2 = -2^8 3^12 (t-5)^6 t (t+27)^2 (degree 12), and the
discriminant 4A'^3 + 27B'^2 = -2^8 3^12 (t-5)^6 t^3 (t+27)^2 (degree 12), so
that E_t, like R_t, is nonsingular exactly when t(t-5)(t+27) != 0.
"""
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
T_VALUES = range(1, 41)
X_VALUES = range(0, 13)


def models(t):
    d = t - 5
    a = -27 * d ** 2 * (t + 3) * (t + 27)
    b = 54 * d ** 3 * (t + 27) * (t ** 2 + 18 * t - 27)
    ae = -27 * d ** 2 * (t + 27) * (t + 243)
    be = 54 * d ** 3 * (t + 27) * (t ** 2 - 486 * t - 19683)
    return a, b, ae, be


def isogeny_identity(t, x):
    a, b, ae, be = models(t)
    x0 = 3 * (t - 5) * (t + 27)
    v = 6 * x0 ** 2 + 2 * a
    u = 4 * (x0 ** 3 + a * x0 + b)
    dd = x - x0
    big_x = x * dd ** 2 + v * dd + u
    lhs = (x ** 3 + a * x + b) * (dd ** 3 - v * dd - 2 * u) ** 2
    rhs = big_x ** 3 + ae * big_x * dd ** 4 + be * dd ** 6
    return lhs == rhs


def certificate():
    grid = [(t, x) for t in T_VALUES for x in X_VALUES]
    isogeny = all(isogeny_identity(t, x) for t, x in grid)
    j3 = j1 = disc = disc_e = True
    for t in T_VALUES:
        a, b, ae, be = models(t)
        j3 &= 1728 * 4 * a ** 3 * t == (t + 27) * (t + 3) ** 3 * (4 * a ** 3 + 27 * b ** 2)
        j1 &= 1728 * 4 * ae ** 3 * t ** 3 == (t + 27) * (t + 243) ** 3 * (4 * ae ** 3 + 27 * be ** 2)
        disc &= 4 * a ** 3 + 27 * b ** 2 == -2 ** 8 * 3 ** 12 * (t - 5) ** 6 * t * (t + 27) ** 2
        disc_e &= (4 * ae ** 3 + 27 * be ** 2
                   == -2 ** 8 * 3 ** 12 * (t - 5) ** 6 * t ** 3 * (t + 27) ** 2)
    # Nondegeneracy of the kernel point: y0^2 = f(x0) is not identically zero.
    a, b, _, _ = models(1)
    x0 = 3 * (1 - 5) * (1 + 27)
    kernel_point_not_2_torsion = x0 ** 3 + a * x0 + b != 0
    out = {
        "grid_x": [min(X_VALUES), max(X_VALUES)],
        "grid_t": [min(T_VALUES), max(T_VALUES)],
        "phi_t_maps_R_t_to_E_t": isogeny,
        "j_R_t_equals_J_3": j3,
        "j_E_t_equals_J_1": j1,
        "discriminant_of_R_t": disc,
        "discriminant_of_E_t": disc_e,
        "kernel_point_not_2_torsion_at_t_1": kernel_point_not_2_torsion,
    }
    if not all(v for k, v in out.items() if not k.startswith("grid")):
        raise SystemExit("velu.py: an identity fails")
    return out


def main():
    text = json.dumps(certificate(), indent=1, sort_keys=True) + "\n"
    if sys.argv[1:] == ["--check"]:
        if text != (HERE / "velu.json").read_text():
            raise SystemExit("velu.json differs")
        print("Family isogeny and j-invariant identities verified")
    else:
        sys.stdout.write(text)


if __name__ == "__main__":
    main()
