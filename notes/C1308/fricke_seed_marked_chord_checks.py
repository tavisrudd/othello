"""Check the marked chord values by elliptic group addition and the first Tate jets by pairwise summation."""

import argparse
import json
from pathlib import Path

from sage.all import (
    EllipticCurve,
    GF,
    PolynomialRing,
    PowerSeriesRing,
    matrix,
    pari,
    vector,
)

HERE = Path(__file__).resolve().parent
P = 349
Q = GF(P)
R = PolynomialRing(Q, "u")


def load(name):
    return json.loads((HERE / name).read_bytes())


def coordinates(base, image, degree):
    return matrix(
        Q, [(image**i).polynomial().padded_list(degree) for i in range(base.degree())]
    )


def endpoint_samples(field, a, b, e, abscissa):
    # With c = y(P)^2 the change (x,y) -> (cx,c*y(P)*y) sends P to
    # (cx,c^2). Its slope products are c times the original ones.
    c = abscissa**3 + a * abscissa + b
    curve = EllipticCurve(field, [a * c**2, b * c**3])
    generator = curve(c * abscissa, c**2)
    central = curve(c * e, 0)
    assert 47 * generator == curve(0) and generator != curve(0)
    points = [j * generator for j in range(1, 24)]
    out = {}
    for order in (47, 94):
        reps = points if order == 47 else [point + central for point in points]
        xs = [point[0] / c for point in reps]
        assert len(set(xs)) == 23
        slopes = {}
        for m in range(2, 10):
            multiples = [m * point for point in reps]
            slopes[m] = [
                (other[1] - point[1]) / (other[0] - point[0])
                for point, other in zip(reps, multiples, strict=True)
            ]
        out[order] = (xs, slopes, c)
    return out


def geometric_values():
    chart = load("fricke_seed_toric_cm_transport.json")
    markings = load("fricke_seed_toric_cm_coordinates.json")
    base = GF(P**6, "a", modulus=R(chart["base_modulus"]))
    # The second 47-line has an irreducible degree-23 abscissa polynomial.
    degree = 6 * 23
    ext = GF(P**degree, "z", modulus=R(pari.ffinit(P, degree).lift().Vecrev()))
    base_root = R(chart["base_modulus"]).change_ring(ext).any_root()
    emb = base.hom([base_root], ext)
    basis = coordinates(base, base_root, degree)

    def descend(x):
        v = basis.solve_left(vector(Q, x.polynomial().padded_list(degree)))
        assert emb(base(list(v))) == x
        return list(map(int, v))

    vals = []
    for row, mark in zip(chart["midpoints"], markings["cm_vertices"], strict=True):
        a, b = [emb(base(v)) for v in row["base_curve_a4_a6"]]
        t = emb(base(mark["t"]))
        B = 1 - (1 - 2 * t**2) ** 2
        target_e = 2 * B / 3
        poly = PolynomialRing(ext, "x")
        x = poly.gen()
        (e,) = [
            v
            for v in (x**3 + a * x + b).roots(multiplicities=False)
            if (target_e / v) ** 2 * (3 * v**2 + a) == B
        ]
        scale = target_e / e
        endpoints = [emb(base(v)) for v in row["endpoints47"]]
        assert emb(base(mark["signed_y"])) * (endpoints[0] - endpoints[1]) == emb(
            base(mark["v"])
        )
        systems = []
        for coefficients in row["ordered_kernels47_ascending"]:
            kernel = poly([emb(base(v)) for v in coefficients])
            line = endpoint_samples(ext, a, b, e, kernel.any_root())
            assert all(kernel(v) == 0 for v in line[47][0])
            systems.append(line)

        endpoint = {"scaled_dx_over_x": descend(scale * e / 180)}
        for side, system in zip(("left", "right"), systems, strict=True):
            for order, (xs, slopes, c) in system.items():
                prefix = f"{side}_{order}_"
                endpoint[prefix + "short_trace"] = descend(scale * sum(xs))
                if order == 94:
                    pairs = [(2, i) for i in range(3, 10)]
                elif side == "left":
                    pairs = [(3, i) for i in range(6, 10)]
                else:
                    pairs = [(2, i) for i in range(3, 7)]
                for m, n in pairs:
                    product = (
                        sum(s * t for s, t in zip(slopes[m], slopes[n], strict=True))
                        / c
                    )
                    endpoint[prefix + f"chord_product_{m}_{n}"] = descend(
                        scale * product
                    )
        assert len(endpoint) == 27
        mixed = []
        for left in (47, 94):
            for right in (47, 94):
                xs = systems[0][left][0]
                ys = systems[1][right][0]
                pairs = ((p * p + p * q + q * q + a) / (p - q) for p in xs for q in ys)
                mixed.append(descend(scale * sum(pairs)))
        vals.append(
            {
                "candidate": mark["candidate_index_zero_based"],
                "endpoint": endpoint,
                "mixed": mixed,
            }
        )
    return vals


def cusp_jets():
    # Up to q^17 the midpoint parameter q^47 contributes only its constant.
    # The inverse Tate term of an affine representative begins at q^(47-j),
    # with j <= 23. One multiplicative abscissa runs through all 23 under Frobenius.
    precision = 18
    roots = GF(P**46, "z", modulus=R([1] * 47))
    z = roots.gen()
    assert z.multiplicative_order() == 47
    series = PowerSeriesRing(roots, "q", default_prec=precision)
    q = series.gen()
    result = []
    for sign in (1, -1):
        w = sign * z
        p = 1 / roots(12) + w / (1 - w) ** 2
        for translate in (1, -1):
            total = series.zero().add_bigoh(precision)
            for j in range(1, 24):
                v = (translate * q**j).add_bigoh(precision)
                r = 1 / roots(12) + v / (1 - v) ** 2
                total += (p * p + p * r + r * r - 1 / roots(48)) / (p - r)
            result.append([int(Q(total[i].trace()) / 2) for i in range(precision)])
    return result


def edge_control(marked):
    field = GF(
        P**6,
        "a",
        modulus=R(load("fricke_seed_toric_cm_transport.json")["base_modulus"]),
    )
    vertices = load("fricke_seed_toric_cm_coordinates.json")["cm_vertices"]
    values = []
    for row, vertex in zip(marked, vertices, strict=True):
        assert row["candidate"] == vertex["candidate_index_zero_based"]
        y = field(vertex["signed_y"])
        seed = field(row["mixed"][0])
        anchor = field(row["endpoint"]["scaled_dx_over_x"])
        values.append(y * seed / anchor)
    ratio = values[0] / values[1]
    unit = ratio ** ((P**6 - 1) // 7)
    assert unit != 1 and unit**7 == 1
    norm = ratio ** (1 + P**2 + P**4)
    torus = norm / norm**P
    assert norm ** (P**2) == norm and torus ** (P + 1) == 1 and torus**50 == 1 / unit

    def encode(v):
        return [int(c) for c in v.polynomial().padded_list(6)]

    return {
        "function": "y * F00 / scaled_dx_over_x",
        "candidates": [row["candidate"] for row in marked],
        "values": [encode(v) for v in values],
        "ratio": encode(ratio),
        "seventh_power_symbol": encode(unit),
        "norm_one_torus": encode(torus),
        "torus_power_50": encode(torus**50),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    marked = geometric_values()
    result = {
        "marked": marked,
        "edge_control": edge_control(marked),
        "cusp_coefficients_0_through_17": cusp_jets(),
    }
    raw = (json.dumps(result, sort_keys=True, separators=(",", ":")) + "\n").encode()
    target = Path(__file__).with_suffix(".json")
    if args.check:
        assert target.read_bytes() == raw
    else:
        target.write_bytes(raw)


if __name__ == "__main__":
    main()
