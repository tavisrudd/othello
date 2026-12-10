"""C1417: rebuild kappa = 4, three-valued landings of the C1404 K=4 search (same seeds) and write
them in model coordinates (apex gauge 1) for hc/membership.jl. Also flags whether each point lies
on a flat torus of the vertex sigma family: not needed for membership in Y.
Replay: python3 -B c1417_k4points.py N  -> k4points.txt (first N such seeds)"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "C1404"))
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
from scipy.optimize import least_squares
import c1404_h3a_search as H

NMAX = int(sys.argv[1])
d = json.load(open(os.path.join(HERE, "..", "C1404", "c1404_h3a_search_k4.json")))
perm = json.load(open(os.path.join(HERE, "..", "C1404", "c1404_exact26.json")))["model_to_lib_permutation"]
seeds = [r["seed"] for r in d["all"] if r["converged"] and r["distinct_z2"] == 3 and r["kappa"] == 4][:NMAX]
with open("k4points.txt", "w") as io:
    for sd in seeds:
        rng = np.random.default_rng(sd)
        t0 = rng.uniform(-np.pi, np.pi, H.N - 1)
        sol = least_squares(H.residual, t0, args=(5, 1.0), method="lm", xtol=1e-15, ftol=1e-15,
                            gtol=1e-15, max_nfev=20000)
        z = H.zof(H.polish(sol.x, 5))
        z = z / z[0]
        kap, _ = H.kappa(z)
        zm = np.zeros(26, complex)
        for a in range(26):
            zm[perm[a]] = z[a]
        assert abs(zm[0] - 1) < 1e-12
        io.write(f"k4seed{sd}_kappa{kap}_vals{H.classify(z)['distinct_z2']} " +
                 " ".join(f"{float(v.real)!r},{float(v.imag)!r}" for v in zm[1:]) + "\n")
        print(sd, kap, H.classify(z)["distinct_z2"])
