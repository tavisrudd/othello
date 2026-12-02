"""Recover marked supersingular kernels and count the distinct coefficient frames."""

import argparse
import json
from collections import Counter
from hashlib import sha256
from pathlib import Path

from sage.all import EllipticCurve, GF, PolynomialRing, prod
from sage.schemes.elliptic_curves.ell_curve_isogeny import compute_isogeny_bmss

HERE = Path(__file__).resolve().parent
P = 349
ELL = 47


def read(key):
    return json.loads((HERE / ("fricke_seed_toric_" + key + ".json")).read_bytes())


def coords(x):
    return tuple(map(int, x.polynomial().padded_list(2)))


def standard_curve(j, scale=1):
    k = j / (1728 - j)
    return EllipticCurve(j.parent(), [3 * k * scale**2, 2 * k * scale**3])


def kernel_from_jet(curve, jet):
    field = curve.base_field()
    jp, slope = field(jet["target_j"]), field(jet["derivative"])
    scale = ELL * curve.j_invariant() * slope / jp
    target = standard_curve(jp, scale)
    h = compute_isogeny_bmss(curve, target, ELL)
    assert h.is_monic() and h.degree() == 23
    assert curve.isogeny(h, check=False).codomain() == target
    return h


def chart_keys(curve, blocks):
    field = curve.base_field()
    z = PolynomialRing(field, "z").gen()
    torsion = (z**3 + curve.a4() * z + curve.a6()).roots(multiplicities=False)
    groups = {}
    for tvec, yvec in blocks:
        t, y = field(tvec), field(yvec)
        u = 1 - 2 * t**2
        assert y**2 == u * (t - 1) and t * t != 1
        x = u * u
        B = 1 - x
        (e,) = [r for r in torsion if 9 * r * r == 4 * B * (3 * r * r + curve.a4())]
        scale = 2 * B / (3 * e)
        assert scale * e == 2 * B / 3 and scale**2 * (3 * e**2 + curve.a4()) == B
        groups.setdefault(coords(x), []).append((t, u, e, scale))
    assert len(groups) == 3
    for family in groups.values():
        assert len(family) == 4 and len({(e, c) for _, _, e, c in family}) == 1
        ts = {t for t, _, _, _ in family}
        assert len(ts) == 4 and ts == {-t for t in ts}
        assert len({u for _, u, _, _ in family}) == 2
    return sorted(groups)


def jet_key(row):
    return tuple(row["target_j"]), tuple(row["derivative"])


def conjugate(pair):
    return pair[0], -pair[1] % P


def compute():
    z = PolynomialRing(GF(P), "z").gen()
    field = GF(P).extension(z**2 - 2, "a")
    nodes = read("transport")["nodes"]
    jets = read("node_jets")["rows_by_transport_node_and_slope"]
    labels = read("node_chart")["labels_by_transport_node_and_slope"]
    blocks = read("marking_formula")["positive_signed_block_t_y_by_transport_midpoint"]
    frames, hashes = [], []
    repeated = 0
    for code, row, tags, dyadic in zip(nodes, jets, labels, blocks, strict=True):
        curve = standard_curve(field(code))
        frames.append(chart_keys(curve, dyadic))
        kernels = [kernel_from_jet(curve, j) for j in row]
        assert len(kernels) == len(set(kernels)) == 48
        assert [coords(h(1)) for h in kernels] == list(map(tuple, tags))
        assert prod(kernels) == curve.division_polynomial(ELL).monic()
        multiplicities = Counter(tuple(j["target_j"]) for j in row)
        repeated += sum(n for n in multiplicities.values() if n > 1)
        raw = bytes_from_coefficients(kernels)
        hashes.append(sha256(raw).hexdigest())

    # An unordered pair fixed by Frobenius consists of two fixed lines or a two-cycle.
    fixed = 0
    for i, code in enumerate(nodes):
        ii = nodes.index(list(conjugate(code)))
        keys = list(map(jet_key, jets[ii]))
        perm = [keys.index(tuple(map(conjugate, jet_key(j)))) for j in jets[i]]
        assert sorted(perm) == list(range(48))
        assert {conjugate(x) for x in frames[i]} == set(frames[ii])
        if i == ii:
            assert all(perm[perm[a]] == a for a in range(48))
            lines = sum(p == a for a, p in enumerate(perm))
            pairs = lines * (lines - 1) // 2 + (48 - lines) // 2
            fixed += sum(conjugate(x) == x for x in frames[i]) * pairs
    nframes = sum(map(len, frames)) * 1128
    # Count on the explicit j=1728 curve. A rational unordered pair there would
    # force the fourth power of Frobenius to have an invariant line modulo 47.
    squares = Counter((y * y) % P for y in range(P))
    cardinality = 1 + sum(squares[(x**3 - x) % P] for x in range(P))
    E = EllipticCurve(GF(P), [-1, 0])
    assert E.cardinality() == cardinality and pow(P - 1, (P - 1) // 2, P) == 1
    trace = P + 1 - cardinality
    t2 = trace**2 - 2 * P
    t4 = t2 * t2 - 2 * P**2
    disc = (t4 * t4 - 4 * P**4) % ELL
    assert pow(disc, (ELL - 1) // 2, ELL) == ELL - 1
    return {
        "kernel_hash_encoding": "48 monic polynomials per midpoint, each with 24 ascending coefficients; quadratic coordinates are little-endian u16",
        "kernel_sha256_by_midpoint": hashes,
        "kernel_count": 48 * len(nodes),
        "branches_at_repeated_endpoints": repeated,
        "unordered_coefficient_frames": nframes,
        "frobenius_fixed_unordered_frames": fixed,
        "unordered_frame_orbits": (nframes + fixed) // 2,
        "j1728_trace_and_fourth_trace_mod47": [trace, t4 % ELL],
        "fourth_frobenius_discriminant_mod47": disc,
    }


def bytes_from_coefficients(kernels):
    return b"".join(
        c.to_bytes(2, "little") for h in kernels for v in h.list() for c in coords(v)
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    raw = (json.dumps(compute(), indent=2) + "\n").encode()
    path = Path(__file__).with_suffix(".json")
    if args.check:
        assert raw == path.read_bytes()
    else:
        path.write_bytes(raw)
    print(
        "Verified all labelled kernels, dyadic frames and the elliptic-fibre Frobenius test."
    )


if __name__ == "__main__":
    main()
