# Consolidated reading copy (Packet V)

The manuscript and verification programs are unchanged from the final delivered Packet V. The archive is reorganized; no new peer review or stochastic limit theorem is implied. See the root disposition and both audit directories.

# Noise chooses six states — focused research packet

## Recommended move

Develop one focused paper about barrierless metastability in ten signed conference oscillators, with the six-oscillator dodecahedral landscape as its energetic contrast. This is a research draft for expert review, not a submitted paper. No contact, submission or authorship assignment has been made.

## Contents

- `main.pdf`, `main.tex`: 12-page manuscript. The ten-mode geometric, mass, conductance and capacitary hitting-time results have self-contained analytic proofs. The six-mode comparison relies on the prior exact classification and an established Morse metastability theorem.
- `literature_audit.md`: incremental search queries, source-depth ledger, priority corrections and proof risks. The prior search log and audit are preserved separately.
- `strogatz_note.md`: optional concise note for a mathematical conversation; not sent.
- `certificates/check_constants.py`, `.txt`: independent exact SymPy checks of the matrix identities, all pair cut spectra, quartic identity, angular normal Hessian, resistance integral and dodecahedral Laplacian polynomial; numerical evaluation of exact six-mode prefactor.
- `certificates/estimate_constant.py`, `.txt`: illustrative randomized quasi-Monte Carlo estimates; not certified error bounds.
- `certificates/explore_order10.py`, `.txt`: 1000-start numerical optimization; not a proof of absence of other minima.
- `certificates/verify_degree.py`, `verify_orbits.py`, `verify_graph.py`: earlier exact six-mode certificates copied from Packet III; previous successful replay is documented in the prior audit, not a new replay here.
- `figures/`: vector figures and source for the new tube figure. The cover comparison is retained from Packet IV, whose full sources are in `../03_exact_geometry/02_ten_oscillators/`.
- Prior Packets III and IV and the full red-team records are in the sibling geometry and audit directories. The original ZIP under `../90_archive/original_deliveries/` retains its exact nested `prior/` contents.

## Reproduce

From the extracted directory, with Python 3, SymPy, NumPy, SciPy and Matplotlib available:

```
python certificates/check_constants.py
python certificates/estimate_constant.py
python certificates/explore_order10.py
python figures/draw.py
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
```

The approximate experiments are optional, and no mathematical theorem depends on their output. The PDF was built using pdfLaTeX with standard TeX Live packages. Previous proof and build materials are in the sibling geometry folders and original-delivery archives.

## Evidence status

Analytic proofs are written out and exact constants have been checked computationally; there is no independent peer review or formal Lean verification. The main open step is a genuine local-to-global Markov-chain limit, including suitable local Poincaré estimates; a full spectral lower bound also needs control of possible nonground traps. The article already proves a sharp mean first-passage law for a specified capacitary initial law. Do not describe it as a theorem for arbitrary starting states.
