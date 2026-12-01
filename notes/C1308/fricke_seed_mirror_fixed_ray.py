"""Test a fixed-line mirror ray starter and a small shift span.

The five global elements satisfy the selected 349 and 7-local conditions.
Private simple-root primes rule out a nonzero projected product of this batch
as a global virtual unit. No general search or ray-class verdict is implied.
"""

import argparse
from hashlib import sha256
import json
from pathlib import Path
from sage.all import ZZ, pari, prod
from fricke_seed_mirror_field import local_decomposition
from fricke_seed_mirror_local import compute as local_compute
from fricke_seed_product_order import BAD_PRIMES, canonical_json
from fricke_seed_virtual_screen import exact_norm_trace, remove_prime_support

HERE = Path(__file__).resolve().parent


def compute():
    pari.allocatemem(200_000_000, 1_000_000_000, silent=True)
    mirror_bytes = (HERE / "fricke_seed_mirror_field.json").read_bytes()
    marked_bytes = (HERE / "fricke_seed_marked_field.json").read_bytes()
    data = json.loads(mirror_bytes)["result"]
    base = pari.Polrev(json.loads(marked_bytes)["base_polynomial"], "z")

    def coefficient(values):
        return pari.Mod(pari.Polrev([pari(c) for c in values], "z"), base)

    def subfield(name):
        model = data["models"][name]
        equation = pari.Polrev(
            [coefficient(c) for c in model["relative_nonleading_coefficients"]] + [1],
            "x",
        )
        _, nf, places = local_decomposition(
            base, model["absolute_polynomial_ascending"], equation, [57, 75, 260, 278]
        )
        selected = [nf.nfmodprinit(place) for root, place in places if root == 57]
        return equation, nf, selected

    cubic_equation, nx, px = subfield("cubic")
    quadratic_equation, ny, py = subfield("quadratic")
    bx, by = list(nx.nf_get_zk()), list(ny.nf_get_zk())

    def residues(nf, element, places):
        return [int(str(nf.nfmodpr(element, place))) for place in places]

    ix = next(i for i, v in enumerate(bx) if len(set(residues(nx, v, px))) == 3)
    iy = next(i for i, v in enumerate(by) if len(set(residues(ny, v, py))) == 2)
    xr, yr = residues(nx, bx[ix], px), residues(ny, by[iy], py)
    scale = next(
        k for k in range(1, 20) if len({(a + k * b) % 349 for a in xr for b in yr}) == 6
    )
    shift = (xr[0] + scale * yr[0]) % 349
    assert (ix, iy, xr, yr, scale, shift) == (
        5,
        15,
        [151, 146, 256],
        [195, 154],
        1,
        346,
    )

    def tower(value, equation):
        equation = equation.subst("x", "y")
        image = value.lift().subst("z", pari.Mod(pari("y"), equation))
        return [
            pari.Mod(image.lift().polcoef(i, "y"), base)
            for i in range(equation.poldegree())
        ]

    a = tower(bx[ix], cubic_equation)
    b = tower(by[iy], quadratic_equation)
    a[0] -= shift
    A = pari.Polrev(a, "y") + scale * b[0]
    B = pari.Polrev([scale * b[1]], "y")
    cubic = cubic_equation.subst("x", "y")
    constant, linear = [
        coefficient(row)
        for row in data["models"]["quadratic"]["relative_nonleading_coefficients"]
    ]

    def tower_row(left, right):
        # Coefficients are y^i X^j z^k, with z exponent varying fastest.
        return [
            str(pol.polcoef(j, "y").lift().polcoef(k, "z"))
            for pol in (left, right)
            for j in range(3)
            for k in range(16)
        ]

    rows = []
    norms = []
    traces = []
    step = 7 * 349**2
    for t in (-2, -1, 0, 1, 2):
        left = A + step * t
        row = tower_row(left, B)
        # Reconstruct both tower polynomials from the serialized coordinates.
        reconstructed = [
            pari.Polrev(
                [coefficient(row[i + j : i + j + 16]) for j in (0, 16, 32)], "y"
            )
            for i in (0, 48)
        ]
        assert reconstructed == [left, B]
        norm, trace = exact_norm_trace(left, B, constant, linear, cubic)
        assert ZZ(norm).valuation(349) == 1 and trace % 349 != 0
        rows.append(row)
        norms.append(ZZ(norm))
        traces.append(ZZ(trace))
    # Independent local lattice computation accepts tower rows directly.
    local = local_compute(rows)
    assert all(r["unit"] and r["depth_25_condition"] for r in local["results"])
    assert all(
        r["shallow_logarithmic_coordinates"] == [[0, 0]] * 3 for r in local["results"]
    )
    checks = []
    for i, (norm, trace) in enumerate(zip(norms, traces)):
        cofactor = abs(norm)
        for p in BAD_PRIMES:
            cofactor //= p ** cofactor.valuation(p)
        support = abs(trace) * prod(
            abs(other) for j, other in enumerate(norms) if i != j
        )
        private = remove_prime_support(cofactor, support)
        obstructed = not private.nth_root(7, truncate_mode=True)[1]
        checks.append(
            {
                "shift": i - 2,
                "norm_sha256": sha256(str(norm).encode()).hexdigest(),
                "norm_349_valuation": int(norm.valuation(349)),
                "trace_mod_349": int(trace % 349),
                "private_good_cofactor_bits": int(private.nbits()),
                "private_good_cofactor_not_seventh_power": bool(obstructed),
            }
        )
    return {
        "schema": 1,
        "mirror_field_sha256": sha256(mirror_bytes).hexdigest(),
        "marked_field_sha256": sha256(marked_bytes).hexdigest(),
        "basis_indices": [ix, iy],
        "base_root": 57,
        "basis_residues": [xr, yr],
        "quadratic_scale": scale,
        "constant_shift": shift,
        "family_step": step,
        "shifts": checks,
        "all_local_depth20": True,
        "full_span_has_private_good_prime_obstructions": all(
            r["private_good_cofactor_not_seventh_power"] for r in checks
        ),
        "local_evaluator_sha256": sha256(
            (HERE / "fricke_seed_mirror_local.py").read_bytes()
        ).hexdigest(),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    output = canonical_json(compute())
    if args.check:
        if output != Path(__file__).with_suffix(".json").read_bytes():
            raise SystemExit("Mirror fixed-ray certificate differs from replay")
        print("Mirror fixed-ray certificate verified")
    else:
        print(output.decode(), end="")


if __name__ == "__main__":
    main()
