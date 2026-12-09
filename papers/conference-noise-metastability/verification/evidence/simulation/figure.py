"""Summarize the switching simulation and draw the illustrative figure.

Usage: python figure.py <data-dir> <out.pdf> <summary.json>
<data-dir> holds eps-*.json and trace/eps-0.0025-replica0.tsv.
No theorem of conference-noise-metastability uses anything here.
"""

import json
import math
import sys
from pathlib import Path

import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

# Numerical orientation constants from the paper (not certified): K/(10g) and 12g/K.
K_OVER_10G = 2.211
RATE = 0.543  # 12 g / K
CROSS_PRED = math.log(2) / RATE  # agreement 1/6 + (5/6) e^{-RATE u} = 7/12


def crossing(curve):
    """First u where the conditioned agreement falls to 7/12 (linear interpolation)."""
    target = 7 / 12
    for (u0, _, a0), (u1, _, a1) in zip(curve, curve[1:]):
        if a0 >= target > a1:
            return u0 + (a0 - target) * (u1 - u0) / (a0 - a1)
    return float("nan")


def main() -> None:
    data, out_pdf, out_json = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
    runs = []
    for p in sorted(data.glob("eps-*.json"), key=lambda p: -float(p.stem[4:])):
        r = json.loads(p.read_text())
        a1 = next(a for u, _, a in r["agreement"] if abs(u - 1.0) < 1e-9)
        runs.append(
            {
                "eps": r["eps"],
                "hops": r["hops"],
                "mean_residence_u": r["mean_residence_u"],
                "mean_residence_u_se": r["mean_residence_u_se"],
                "outside_fraction": r["outside_fraction"],
                "crossing_7_12": round(crossing(r["agreement"]), 4),
                "conditioned_agreement_u1": a1,
                "agreement": r["agreement"],
            }
        )
    summary = {
        "used_by_proofs": False,
        "predicted_residence_K_over_10g": K_OVER_10G,
        "predicted_crossing_Kln2_over_12g": round(CROSS_PRED, 4),
        "predicted_agreement_u1": 1 / 6 + 5 / 6 * math.exp(-RATE),
        "runs": [{k: v for k, v in r.items() if k != "agreement"} for r in runs],
    }
    out_json.write_text(json.dumps(summary, indent=1) + "\n")

    plt.rcParams.update(
        {
            "font.size": 9,
            "font.family": "DejaVu Sans",
            "axes.spines.top": False,
            "axes.spines.right": False,
            "pdf.fonttype": 42,
        }
    )
    fig, (ax_t, ax_a, ax_r) = plt.subplots(
        1, 3, figsize=(9.2, 2.9), constrained_layout=True, gridspec_kw={"width_ratios": [1.25, 1, 1]}
    )
    ink = "#1f2a36"

    # (a) valley-index trace at eps = 0.0025: nearest valley, grey when outside the cores
    tr = np.loadtxt(data / "trace" / "eps-0.0025-replica0.tsv")
    u, idx, m = tr[:, 0], tr[:, 1], tr[:, 2]
    core = m > 0.95
    ax_t.scatter(u[core], idx[core], s=2.0, color=ink, lw=0, label="in a core ($m>0.95$)")
    ax_t.scatter(u[~core], idx[~core], s=2.0, color="#b8c0c8", lw=0, label="outside")
    ax_t.set_yticks(range(1, 7))
    ax_t.set_ylim(0.5, 7.4)
    ax_t.set_xlim(0, u.max())
    ax_t.set_xlabel(r"rescaled time $u=\varepsilon^{3/2}t$")
    ax_t.set_ylabel("nearest valley")
    ax_t.set_title(r"(a) one trajectory, $\varepsilon=2.5\times10^{-3}$", fontsize=9, loc="left")
    ax_t.legend(loc="upper center", ncol=2, fontsize=7, frameon=False, markerscale=3, handletextpad=0.2)

    # (b) conditioned agreement curves versus the chain prediction
    shown = [r for r in runs if r["eps"] in (0.01, 0.0025, 0.000625, 0.0003125)]
    blues = ["#9ec5e8", "#5b9bd5", "#2e6aa8", "#0b3a6e"]
    styles = [":", "-.", "--", "-"]
    uu = np.linspace(0, 6, 200)
    ax_a.plot(uu, 1 / 6 + 5 / 6 * np.exp(-RATE * uu), color="#c0392b", lw=1.6, label="chain limit")
    for r, c, ls in zip(shown, blues, styles):
        ag = np.array(r["agreement"])
        ax_a.plot(ag[:, 0], ag[:, 2], color=c, ls=ls, lw=1.4, label=rf"$\varepsilon={r['eps']:g}$")
    ax_a.axhline(1 / 6, color="#888888", lw=0.8, ls=(0, (1, 2)))
    ax_a.set_xlim(0, 6)
    ax_a.set_ylim(0, 1.02)
    ax_a.set_xlabel(r"lag $u$")
    ax_a.set_ylabel("same valley at lag $u$")
    ax_a.set_title("(b) valley autocorrelation", fontsize=9, loc="left")
    ax_a.legend(fontsize=6.5, frameon=False, loc="upper right")

    # (c) mean residence time (rescaled) versus eps, with the predicted limit
    eps = np.array([r["eps"] for r in runs])
    res = np.array([r["mean_residence_u"] for r in runs])
    se = np.array([r["mean_residence_u_se"] for r in runs])
    ax_r.errorbar(eps, res, yerr=2 * se, fmt="o", ms=4, color=ink, capsize=2, lw=1)
    ax_r.axhline(K_OVER_10G, color="#c0392b", lw=1.4)
    ax_r.text(eps.min() * 1.05, K_OVER_10G - 0.06, r"$K/(10g)$", color="#c0392b", fontsize=8, va="top")
    ax_r.set_xscale("log")
    ax_r.set_xlabel(r"$\varepsilon$")
    ax_r.set_ylabel(r"mean residence, units of $\varepsilon^{-3/2}$")
    ax_r.set_title("(c) core-to-core residence", fontsize=9, loc="left")
    ax_r.set_ylim(min(1.9, K_OVER_10G - 0.3), max(res + 2 * se) + 0.1)
    fig.savefig(out_pdf)


if __name__ == "__main__":
    main()
