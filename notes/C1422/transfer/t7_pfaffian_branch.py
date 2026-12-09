"""C1422 transfer test T7 (numerical, double precision; numpy): branch values of the degree-three
Pfaffian map P^1 -> pencil of notes/C1421/checks/check_equivariant_pfaffian.py, compared with the
special members (chordal t^2 = 9/5, five-A2 t^2 = -1/3, Fermat t^2 = -3, z = 27: t^2 = 1/3).
The C1421 script is executed unchanged (its JSON goes to stdout first); critical values are
independent of the basis of the two-dimensional Hom space."""
import os, runpy, sys
import numpy as np
here = os.path.dirname(os.path.abspath(__file__))
g = runpy.run_path(os.path.join(here, "..", "..", "C1421", "checks", "check_equivariant_pfaffian.py"))
a, b = np.array(g["a_coef"]), np.array(g["b_coef"])      # binary cubics in (alpha, beta), highest power of alpha first
da, db = np.polyder(a), np.polyder(b)
wr = np.polysub(np.polymul(a, db), np.polymul(da, b))    # Wronskian in the chart beta = 1 (degree <= 4)
print("Wronskian coefficients (abs):", [float(f"{abs(v):.4g}") for v in wr])
crit = list(np.roots(wr)); n_inf = 4 - len(crit)
print("critical points in the chart alpha/beta:", [complex(np.round(c, 6)) for c in crit], "; at infinity:", n_inf)
vals = []
for cpt in crit:
    av, bv = np.polyval(a, cpt), np.polyval(b, cpt)
    vals.append(bv / av if abs(av) > 1e-12 else np.inf)
if n_inf: vals += [b[0] / a[0] if abs(a[0]) > 1e-12 else np.inf] * n_inf
print("critical values t = b/a:", [complex(np.round(v, 8)) for v in vals])
print("critical values t^2:", [complex(np.round(v * v, 8)) for v in vals])
# multiplicity structure: distinct critical points and fibres over the special members
dist = []
for cpt in crit:
    if not any(abs(cpt - d) < 1e-4 for d in dist): dist.append(cpt)
print("distinct finite critical points:", len(dist))
for name, t2 in (("chordal", 9 / 5), ("five-A2", -1 / 3), ("Fermat", -3), ("z=27", 1 / 3)):
    for sgn in (1, -1):
        t = sgn * np.sqrt(complex(t2))
        fib = np.roots(np.polysub(b, t * a))
        sep = min(abs(fib[i] - fib[j]) for i in range(len(fib)) for j in range(i))
        print(f"  fibre over {name} t={complex(np.round(t, 6))}: {len(fib)} finite points, min separation {sep:.3e}")
for name, coef in (("Segre (b = 0)", b), ("conference (a = 0)", a)):
    fib = np.roots(coef); sep = min(abs(fib[i] - fib[j]) for i in range(len(fib)) for j in range(i)) if len(fib) > 1 else float('nan')
    print(f"  fibre over {name}: {len(fib)} finite points, min separation {sep:.3e}")
