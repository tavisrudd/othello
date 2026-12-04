"""Compare marking and signed ratio with the original point evaluator."""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
CARD = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(CARD / "stage4e-analytic-fit"), str(CARD / "stage4e-complex")]

import json
from pilot import FITS, Sections, torus_basis
import numpy as np
from fit import Theta
from lifts import data as lift_data


def audit(marking):
    data = np.load(CARD / "stage4e-complex" / f"{marking}-points.npz", allow_pickle=False)
    coeff = np.load(CARD / "stage4e-analytic-fit" / FITS[marking], allow_pickle=False)["coeff"]
    sections = Sections(data, coeff, marking)
    ref = Theta(data["Z"], data["a"], data["b"], 7)
    frame, from_root, _ = lift_data(2 if marking == "w" else 1, marking)
    axis = (2 * from_root[:, 3]) if marking == "w" else (6 * from_root[:, 0])
    assert np.max(abs(frame - sections.Z)) < 1e-11
    assert np.max(abs(axis - sections.p - sections.Z @ sections.q)) < 1e-11
    basis = torus_basis(sections.axis_a, sections.axis_b)
    origin = basis @ (np.arange(1, 9) / 11)
    points = [(0.17, 0.29), (0.63, 0.71), (0.11, 0.43), (0.37, 0.55)]
    discrepancy = []
    for x, y in points:
        t = x + sections.tau * y
        z = origin[:5] + sections.Z @ origin[5:] + axis * t
        want = 2 * np.log(abs(ref.level3(z) @ coeff))
        want += 2 * np.log(abs(ref.level3(-z) @ coeff))
        want -= 12 * np.log(abs(ref.level1(z)))
        observed = 2 * sections.on_axis(origin, t, 3)[0]
        observed += 2 * sections.on_axis(-origin, -t, 3)[0]
        observed -= 12 * sections.on_axis(origin, t, 1)[0]
        discrepancy.append(abs(want - observed))
    assert max(discrepancy) < 2e-6
    other_name = "w-fit-r6.npz" if marking == "w" else "z-fit-r7.npz"
    other_coeff = np.load(CARD / "stage4e-analytic-fit" / other_name, allow_pickle=False)["coeff"]
    other = Sections(data, other_coeff, marking)
    anchor = 0.17 + sections.tau * 0.29
    current_mean = sections.mean(origin, [anchor])[0][0]
    other_mean = other.mean(origin, [anchor])[0][0]
    return {
        "compared_points": len(points),
        "max_abs_log_ratio_error": round(max(discrepancy), 12),
        "first_fibre_abs_change_between_fits": round(abs(current_mean - other_mean), 12),
    }


if __name__ == "__main__":
    print(json.dumps({marking: audit(marking) for marking in ("z", "w")}, sort_keys=True))
