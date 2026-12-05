"""Certified high-precision replay of the exact-source mixed Chen integral."""

import argparse
import sys
from pathlib import Path

from flint import acb, arb, arb_mat, ctx

PERIODS_DIR = Path(__file__).resolve().parents[1] / "stage-b-periods"
sys.path.insert(0, str(PERIODS_DIR))

from chen import I, endpoint, initialize, integrate_chen_path  # noqa: E402
from periods import candidate, system, trace_loop  # noqa: E402


def calibrated_initial(order):
    """Enclose the initial primitive for the fixed geometric polynomial."""
    loops = [
        trace_loop(pole, radius, order)
        for pole, radius in [(acb(5), 2), (acb(27), 4), (acb(arb(729) / 5), 10)]
    ]
    assert [loop[0] for loop in loops] == [
        [[1, 0], [-1, 1]],
        [[2, 3], [-1, -1]],
        [[1, 3], [0, 1]],
    ]
    matrix, _, candidate_rhs = system(loops)
    flat_matrix = arb_mat([row[8:] for row in matrix])
    rhs = arb_mat([[entry] for entry in candidate_rhs])
    transpose = flat_matrix.transpose()
    normal = transpose * flat_matrix
    assert not normal.det().contains(0)
    primitive = normal.solve(transpose * rhs)
    residual = flat_matrix * primitive - rhs
    assert all(residual[i, 0].contains(0) for i in range(len(matrix)))
    initial = [-primitive[i, 0] for i in range(6)]
    print("Exact-source calibration residual enclosure verified")
    return candidate(), initial


def rounded(ball, places):
    scale = 10**places
    integer = (ball * scale + arb(1) / 2).floor().unique_fmpz()
    assert integer is not None, f"insufficient precision for {places} decimal places"
    integer = int(integer)
    whole, fractional = divmod(abs(integer), scale)
    sign = "-" if integer < 0 else ""
    return f"{sign}{whole}.{fractional:0{places}d}"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--digits", type=int, default=210)
    parser.add_argument("--order", type=int, default=440)
    parser.add_argument("--places", type=int, default=30)
    args = parser.parse_args()
    ctx.dps = args.digits
    ctx.cap = args.order
    coefficients, initial = calibrated_initial(args.order)
    periods, vectors = initialize(coefficients, initial, args.order)
    seed = acb(7)
    p = arb(27).sqrt()
    anchor = I * p
    sqrt_five = arb(5).sqrt()
    poles = [acb(root) for root in (sqrt_five, -sqrt_five, 27 / sqrt_five,
                                    -27 / sqrt_five, p, -p)]
    correction = (4860 / p) * ((7 - p) / (7 + p)).log()
    seed_endpoint = endpoint(periods, vectors)

    def integrate(vertices, start_periods, start_vectors):
        return integrate_chen_path(
            vertices, start_periods, start_vectors, poles, coefficients,
            args.order, certify=True,
        )

    straight_periods, straight_vectors, integral, steps = integrate(
        [seed, anchor], periods, vectors,
    )
    anchor_endpoint = endpoint(straight_periods, straight_vectors)
    straight = -2 * arb.pi() * (seed_endpoint - anchor_endpoint - integral).imag + correction

    detour_periods, detour_vectors, detour_integral, detour_steps = integrate(
        [seed, acb(7, 3), anchor], periods, vectors,
    )
    detour = -2 * arb.pi() * (
        seed_endpoint - endpoint(detour_periods, detour_vectors) - detour_integral
    ).imag + correction

    reflected_periods, reflected_vectors, reflected_integral, reflected_steps = integrate(
        [anchor, -seed], straight_periods, straight_vectors,
    )
    reflected = -2 * arb.pi() * (
        endpoint(reflected_periods, reflected_vectors) - anchor_endpoint + reflected_integral
    ).imag - correction

    detour_defect = straight - detour
    reflection_defect = straight + reflected
    assert detour_defect.contains(0)
    assert reflection_defect.contains(0)
    result = rounded(straight, args.places)
    assert rounded(detour, args.places) == result
    assert rounded(-reflected, args.places) == result
    print("Chen steps (straight, detour, reflection):", steps, detour_steps, reflected_steps)
    print("Canonical mixed value at u=7:", straight.str(75))
    print(f"Rounded to {args.places} decimal places:", result)
    print("Absolute radius bound:", straight.rad().abs_upper().str(12))
    print("Detour discrepancy bound:", detour_defect.abs_upper().str(12))
    print("Deck reflection discrepancy bound:", reflection_defect.abs_upper().str(12))


if __name__ == "__main__":
    main()
