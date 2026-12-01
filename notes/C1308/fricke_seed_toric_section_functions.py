"""Evaluate two global sections on marked points of a supersingular fibre."""

import argparse
from hashlib import sha256
import json
from pathlib import Path

from sage.all import EllipticCurve, GF, PolynomialRing
from sage.schemes.elliptic_curves.ell_finite_field import supersingular_j_polynomial


Q = 349


def coefficients(value):
    return list(map(int, value.polynomial().padded_list(2)))


def compute():
    base = GF(Q)
    polynomial_ring = PolynomialRing(base, "B")
    field = base.extension(polynomial_ring.gen()**2 - 2, "b")
    supersingular = supersingular_j_polynomial(Q, use_cache=False)
    for t_integer in range(2, Q):
        if t_integer == Q - 1:
            continue
        t = base(t_integer)
        u = 1 - 2 * t**2
        if not u:
            continue
        x = u**2
        j = 64 * (4 * x - 1)**3 / x
        if j not in (0, 1728) and supersingular(j) == 0:
            break
    else:
        raise ArithmeticError("No suitable supersingular fibre")

    t, x, j = map(field, (t, x, j))
    E = EllipticCurve(field, [0, 2 * (1 - x), 0, 1 - x, 0])
    assert E.j_invariant() == j
    assert abs(E.trace_of_frobenius()) == 2 * Q
    y = ((1 - 2 * t**2) * (t - 1)).sqrt()
    y = min((y, -y), key=coefficients)
    assert y

    division = E.division_polynomial(47).monic()
    factors = []
    for kernel, multiplicity in division.factor():
        assert multiplicity == 1 and kernel.degree() == 23 and kernel.is_monic()
        factors.append(kernel)
    assert len(factors) == 48
    factors.sort(key=lambda kernel: [coefficients(value) for value in kernel.list()])
    chosen = []
    seen = set()
    for kernel in factors:
        if kernel[22] in seen:
            continue
        chosen.append(kernel)
        seen.add(kernel[22])
        if len(chosen) == 3:
            break
    assert len(chosen) == 3
    kernels = []
    endpoints = []
    for kernel in chosen:
        endpoint = E.isogeny(kernel).codomain().j_invariant()
        endpoints.append(endpoint)
        kernels.append({
            "kernel_ascending": [coefficients(value) for value in kernel.list()],
            "endpoint_j": coefficients(endpoint),
            "abscissa_sum": coefficients(-kernel[22]),
        })

    assert len(set(endpoints)) == 3
    rows = []
    for left, right in ((0, 1), (0, 2), (1, 0)):
        r_left, r_right = -chosen[left][22], -chosen[right][22]
        U = (r_left + r_right) / t
        V = y * (r_left - r_right) / (t * (t - 1))
        z, w = endpoints[left], endpoints[right]
        rows.append({
            "ordered_kernel_indices": [left, right],
            "s": coefficients(z + w),
            "p": coefficients(z * w),
            "v": coefficients(y * (z - w)),
            "U": coefficients(U),
            "V": coefficients(V),
        })

    assert rows[0]["U"] != rows[1]["U"]
    assert rows[0]["U"] == rows[2]["U"]
    assert any(rows[0]["V"])
    assert rows[0]["V"] == coefficients(-field(rows[2]["V"]))
    return {
        "field": "F349[b]/(b^2-2)",
        "t": t_integer,
        "x": coefficients(x),
        "midpoint_j": coefficients(j),
        "dyadic_y": coefficients(y),
        "kernels": kernels,
        "section_values": rows,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    data = (json.dumps(compute(), indent=2) + "\n").encode()
    path = Path(__file__).with_suffix(".json")
    if args.check:
        assert data == path.read_bytes()
    else:
        path.write_bytes(data)
    print(f"{path.name} {sha256(data).hexdigest()}")


if __name__ == "__main__":
    main()
