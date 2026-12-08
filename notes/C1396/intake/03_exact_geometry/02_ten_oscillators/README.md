# Consolidated reading edition — 2026-12-08

`main.tex` and `main.pdf` incorporate the known editorial/priority corrections and status updates. Mathematical proof bodies and verification programs are retained, not re-certified by this editorial pass. Original immutable sources and PDFs are in `90_archive/original_deliveries/` at the bundle root. The historical audit line numbers apply to the original ZIP sources, not this edition. See the root DISPOSITION and the editorial diff in `07_reproducibility/editorial_patches/`.

# When an energy landscape becomes a graph
Research packet 04 · 8 December 2026

## Reading order

`main.pdf` is a self-contained 18-page mathematical manuscript. Start with Sections 1–4 (the exact cut-to-relaxation law, the complete order-ten ground-state graph, and the junction slowing law). Section 5 extends the phenomenon to square-order Paley conference matrices. Sections 6–7 develop the general reciprocal-compactification and excess-intersection framework and its first nontrivial application. Section 8 audits the six-oscillator results from Packet III. Section 9 states the precise open problems.

The result most directly relevant to synchronization is Theorem 2.1: the positive optical exchange eigenvalues determine the paired linear relaxation rates along any circle joining binary spectral ground states. The order-ten graph and singular junctions provide an exact demonstration of what the formula means dynamically.

## Proof and verification layers

- **Analytic proofs:** the general cut/Hessian law, entire order-ten real ground-state set, reduced spectral equilibrium curve, exact arc lengths, quartic junction energy, symmetric algebraic slowing law, square-Paley polygon-space construction, reduced base-locus support classification, normal-cone multiplicity criterion, degree formula, and a simplified analytic boundary proof at order six.
- **Exact finite certificates:** order-ten support/rank census; finite-field boundary polynomial; transverse tangent-cone tests at one rational sample per maximal component (openness gives the generic multiplicities); all binary-pair cut spectra; arithmetic identity for the quartic. Replayed order-six orbit, stationarity, Hessian, boundary, and graph checks.
- **Classical mathematical inputs:** matrix-tree theorem, local stable-foliation and center-manifold results, standard Segre-class/projective-degree identities and Khovanskii–Teissier log-concavity. These are not formalized in Lean here.
- **Not proved:** exact order-ten generic degree, remaining two Segre numbers, exhaustive order-ten zero-torque critical set, absence of spurious order-ten local minima, higher Paley ground states using three or more line directions, singular graph diffusion limits. The proof of the order-ten ground-state classification does not depend on the uncomputed degree.
- **Evidence scope:** no recent AI-assisted research claim is imported as a theorem. No claim of priority or independent peer review is made. The new work is a manuscript and finite exact computational certificate, not a complete proof-assistant development.

## Reproduce

Python 3 and SymPy are required for the checkers. From `certificates/`:

```sh
python certify_order10.py
python verify_degree.py
python verify_orbits.py
python verify_graph.py
```

The included `.txt` files are saved outputs from these commands. The rank computations mod 101 are exact over characteristic zero by the Hadamard bound explained in the text. All nontrivial tangent-cone checks use rational arithmetic and polynomial gcds, not numerical tolerances. The original order-six scripts also check selected Hermitian identities from the earlier packets; these are not prerequisites for the new real results.

From the archive root:

```sh
python figures/draw.py    # requires NumPy and Matplotlib; optional
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
```

The figure PDFs are already supplied, so rendering the LaTeX does not require Python. Figures are illustrations of proved combinatorial and spectral results, not certificates themselves.
