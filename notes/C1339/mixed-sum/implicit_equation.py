"""Reference semantics for the affine equation in the Stage 3b report.

The large instances are returned as determinant specifications. The small
control evaluates the same normal-form, coefficient and specialization steps.
"""

import argparse
import hashlib
import itertools
import json
import math
from functools import cache
from pathlib import Path

import sympy as sp

HERE = Path(__file__).resolve().parent


def degree_profile(chart):
    """Compute degrees from the input arithmetic, independently of the producer."""
    degrees = []
    names = set(chart["variables"])
    for op, *arguments in chart["gates"]:
        if op == "input":
            degree = int(arguments[0] in names)
        elif op == "const":
            degree = 0
        else:
            a, b = (degrees[j] for j in arguments)
            degree = {"add": max, "mul": lambda x, y: x + y}[op](a, b)
        degrees.append(degree)
    return {key: [degrees[j] for j in indices] for key, indices in (
        ("equations", chart["equations"]), ("fifth_point_lifts", chart["fifth_point_lifts"]))}


def specification(filename, projection_degree, fibre_multiplicity):
    encoded = (HERE / filename).read_bytes()
    chart = json.loads(encoded)
    bounds = degree_profile(chart)
    assert bounds == chart["degree_upper_bounds"]
    ds = [n + 1 for n in bounds["equations"]]
    assert len(ds) == len(chart["variables"]) == 13
    box = math.prod(ds)
    column_bound = sum(n - 1 for n in ds) + max(1, *bounds["fifth_point_lifts"])
    return {
        "input": filename,
        "sha256": hashlib.sha256(encoded).hexdigest(),
        "pure_powers": ds,
        "standard_monomials": box,
        "max_degree_in_inverse_deformation": box * column_bound,
        "finite_characteristic_degree": projection_degree,
        "geometric_map_degree": fibre_multiplicity,
        "reduced_weierstrass_x_degree": projection_degree // fibre_multiplicity,
        "source_variables_in_separator": chart["variables"],
        "output_gates_in_separator": chart["fifth_point_lifts"],
        "recipe": [
            "In graded order reduce u_i^d_i to -w F_i; choose first eligible i.",
            "Take det(T I - mult(sum b_i u_i + c x_lift + d y_lift)).",
            "Take the highest nonzero coefficient in w; divide by its leading coefficient in T.",
            "Only now set all b_i=0, c=1, d=lambda.",
            "Take the unique monic geometric_map_degree-th root in T.",
            "Over the affine base invert coefficient denominators and the x-discriminant.",
            "At lambda=0 set P=P(T,0), Z=-partial_lambda P(T,lambda)|0.",
            "On P'(x5)*(y5*P'(x5)+Z(x5)) != 0 the reduced equation is P(x5)=0."
        ]
    }


def finite_characteristic(equations, variables, outputs, powers):
    """Literal determinant evaluation for inputs small enough to expand.

    equations and outputs are input polynomials over an exact coefficient
    field. In the large examples the input polynomials use shared arithmetic
    gates whose identifiers and coefficient field are recorded in the JSON.
    """
    variables = tuple(variables)
    terms = [sp.Poly(f, *variables).terms() for f in equations]
    for polynomial, degree in zip(terms, powers, strict=True):
        assert all(sum(exponents) < degree for exponents, _ in polynomial)
    w, T = sp.symbols("w T")
    weights = sp.symbols(f"b0:{len(variables) + len(outputs)}")
    separator = sum(a*b for a, b in zip(weights, (*variables, *outputs), strict=True))
    basis = list(itertools.product(*(range(d) for d in powers)))
    indices = {monomial: index for index, monomial in enumerate(basis)}

    @cache
    def normal(monomial):
        for i, bound in enumerate(powers):
            if monomial[i] < bound:
                continue
            residual = list(monomial)
            residual[i] -= bound
            column = {}
            for exponent, coefficient in terms[i]:
                argument = tuple(a+b for a, b in zip(residual, exponent, strict=True))
                for entry, value in normal(argument).items():
                    column[entry] = column.get(entry, 0) - w*coefficient*value
            return column
        return {indices[monomial]: 1}

    operator = sp.zeros(len(basis))
    for exponent, coefficient in sp.Poly(separator, *variables).terms():
        for j, basis_vector in enumerate(basis):
            argument = tuple(a+b for a, b in zip(exponent, basis_vector, strict=True))
            for i, value in normal(argument).items():
                operator[i, j] += coefficient*value
    characteristic = sp.Poly(operator.charpoly(T).as_expr(), w)
    finite = sp.Poly(characteristic.LC(), T)
    finite = sp.cancel(finite.as_expr() / finite.LC())
    return finite, T, weights, characteristic.degree()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    u, v, lam = sp.symbols("u v lambda")
    # Independently check the finite coefficient, an escaping solution and
    # the selection of one of two Weierstrass y-branches by differentiation.
    finite, T, weights, degree = finite_characteristic(
        [u*(u-1), v-u], (u, v), (1+u, 3-v), (3, 2))
    specialization = dict(zip(weights, (0, 0, 1, lam), strict=True))
    polynomial = sp.factor(finite.subs(specialization))
    assert sp.expand(polynomial-(T-1-3*lam)*(T-2-2*lam)) == 0
    x_polynomial = polynomial.subs(lam, 0)
    selector = -sp.diff(polynomial, lam).subs(lam, 0)
    for x, y in ((1, 3), (2, 2)):
        assert selector.subs(T, x) == y*sp.diff(x_polynomial, T).subs(T, x)
    m = 19200
    coords = sp.eye(5)*6-sp.ones(5)
    embedding = sp.eye(4).col_join(sp.Matrix([[m, 0, 0, 0]]))
    scaled = embedding.T * coords * embedding
    bound = 12 * 240 * 864**2
    lower = int(6*sp.trace(scaled))
    assert math.gcd(*(int(x) for x in scaled)) == 1 and lower > bound
    data = {
        "mixed": specification("chart-circuit.json", 4320, 1),
        "control": specification("chart-control.json", 38880, 6),
        "boundary": {"shear": m, "singular_degree_bound": bound,
                     "boundary_degree_lower_bound": lower},
        "two_point_check": {"highest_inverse_deformation_power": degree,
                            "finite_polynomial": str(polynomial)}
    }
    payload = json.dumps(data, indent=2) + "\n"
    if args.check:
        assert (HERE / "equation.json").read_text() == payload
    else:
        print(payload, end="")


if __name__ == "__main__":
    main()
