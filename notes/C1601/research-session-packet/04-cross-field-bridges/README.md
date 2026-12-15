# Cross-field bridges for transversal leakage

The main report is `cross-field-bridges.pdf`; its source is `cross-field-bridges.tex`.

The report develops five connections to Tavis Rudd's research portfolio:

1. The six-point icosahedral carrier gives an exact two-coefficient quartic optimization, with extrema at the six carrier axes or ten Segre nodes. An explicit Hermitian family built from the golden conference projectors has fully symmetric second and fourth moments but a sixth moment that recovers the conference cubic up to sign. A separate sixth-moment theorem supplies an all-input leakage certificate.
2. Positive moment compression reduces the earlier spectral realization's auxiliary length from 16N to O(d log(eN/d)), preserving the entire compressed evolution and exact distance when the degree-d witness is present.
3. Additive collisions relate time-averaged survival to the phasor work. Homometric charge laws show that even full survival data do not identify the laws.
4. Matrix-valued moment series compose exactly through concatenated encodings. Scalar moment lists do not retain enough orientation information.
5. The average-leakage potential is Morse–Bott at its zero set. Its logical fibers have equal Gibbs mass under symmetric noise, while a logical Markov limit still requires proof. The oscillator paper's quartic-junction mechanism cannot be imported directly.

The report separates proved deductions from conditional applications. The golden Hamiltonian supplies explicit moment data. A CSS existence argument couples repeated copies to a nontrivial transversal logical parity gate on 120 six-level sites, with distance at least seven. No concrete parity-check matrices are supplied. Whether the conference term changes an optimal leakage barrier remains open: the sharp moment maxima in this example occur where the conference cubic vanishes.

## Verify

Requires Python 3, NumPy and SymPy:

```sh
python3 verify.py
```

`results.json` records a successful run. Exact checks cover the group action and Molien coefficients, polynomial SOS and golden moment identities, rational positive cubature, homometric autocorrelations, and matrix-valued moment composition. Numerical checks supplement the commutator and sixth-moment inequalities.

## Build

On a standard TeX installation:

```sh
pdflatex -interaction=nonstopmode -halt-on-error cross-field-bridges.tex
pdflatex -interaction=nonstopmode -halt-on-error cross-field-bridges.tex
```

The report's references link the primary portfolio repositories. No repository was modified or published. `REVIEW.md` records the internal red-team boundary. This work has not received external peer review or an exhaustive novelty review.

The archive also includes the preceding quantitative certificate manuscript and the earlier classification manuscript as background. Their general concatenation distance statements are lower bounds; exact distance is asserted only where a witness is given.
