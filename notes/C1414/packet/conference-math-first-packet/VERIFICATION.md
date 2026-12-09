# Verification and trust boundaries

## Reproduce

Requirements: Python 3, SymPy and NumPy (`requirements.txt`). Run `./run.sh` from the packet root. No external data downloads or GitHub clone are needed for the experiments. `results/environment.txt` records the run environment. All three scripts completed successfully during this review.

- `check_connections.py`: exact rational/integer checks of the density-wave matrix and signed-permutation equivalence, golden lattice actions, signed stabilizer and modular heart, four-site determinant/fourth-trace classifications, order-six cut spectra, magnetic block formula and order-ten indicator-support enumeration. It checks four conference orders and 4,286 four-sets. It is not a formalization of the complete portfolio proofs.
- `check_slodowy.py`: exact finite group computation from even permutations of five letters, constructs the adjacency in the 2002 paper's odd-function carrier, verifies all 60 conjugations and the sign swap under the squaring identification. The numerical indexing convention is printed. No need to trust a floating eigenvector for this calculation.
- `check_paley_fft.py`: exact integer matrix identities at five square orders, followed by numerical float64 cross-checks of matvec, gradient and Hessian-vector against direct matrix products for 100 phase configurations. Numerical closeness is not an exact machine-arithmetic proof. The FFT formula is proved using standard convolution. No production speedup measured.

## Mathematical status

Proved in the notes under stated assumptions: golden operator powers and lattice automorphism at n=6; elementary projection separation bound; three-distance magnetic parity-sector formula and gap comparison; conditional radial-anisotropy optimizer; order-six Gram uniqueness/rank obstruction; quartic necessary obstruction and indicator equivalence for straight motions; four-site particle-hole-invariant probability and ideal independent-snapshot sample bound; Paley transform and gradient/Hessian formulas. Some of these are elementary consequences of well-established results and no priority claim is made. The group sign-swap calculation is an exact finite certificate; an independent human or formal checker can audit it.

Depends on existing portfolio theorem: recovery from all aligned four-sets. The theorem is used within its stated scope, not re-proved or independently audited here. Similarly the earlier order-26 census and orbital analysis are previous packet results and known combinatorial classification; not rerun in this packet. The current Chordal abstract, introduction and §§9–10 and Balanced Cuts introduction were inspected via raw source. Other paper scope is based on the current abstracts and prior reviewed sections, not a complete fresh proof audit. The live noise TeX was not retrieved via the guessed filename in this turn; consult `body.tex` and the prior full review, and re-open current source before edits.

## Not established

Publication novelty of unsigned tomography, higher-order spin obstruction algebra, quantitative material applications, general symmetric saturation or other proposed results. No physical measurements were obtained. No actual magnetic parameter set was fitted. No crystallographic indexing benchmark or phason simulation was run. No new stochastic convergence theorem, thermodynamic phase transition, production performance benchmark, or Ergodis integration was established. Some references were checked at abstract/metadata level only; the audit identifies them. The full 1988 crystallographic classification, exact Bleher section and 2025 density-wave full metadata need further source review; the relevant 2025 equations themselves were retrieved. The new packet contains no original manuscripts and does not apply changes to repositories. Proposed edits were not compiled with the papers or Lean-checked. Exact and floating tests are explicitly distinguished.

## Integrity

`SHA256SUMS` covers every distributed file except itself. Verify from the packet directory with `sha256sum -c SHA256SUMS` before changing files. A rerun overwrites result JSON files; numerical values may change slightly by NumPy/FFT version, so verify archive integrity first. The ZIP archive was tested for integrity after creation.

## Mathematics-first supplement

Run `python code/check_reciprocal.py` from the packet root; it requires NumPy and uses the packaged Paley base code. It checks the integer conference identity, re-enumerates binary points at n=10 and n=26, verifies the order-ten simplex Gram, checks all support partitions and maximality, computes signed-projective orbit keys and exact modular rank lower bounds (prime 1,000,000,007 verified by trial division). For each 1D or 3D torus, a dimension lower bound plus a tangent upper bound proves equality. For polygon components, irreducibility and smoothness require the separate mathematical proof in note 05. No numerical rank decision or finite-field factorization is promoted to a characteristic-zero theorem. The script does not compute a complete primary decomposition or certify scheme multiplicities. Binary Gram span follows from modular rank and the general dimension upper bound.

The inherited earlier scripts remain in the archive. Reproduction of the entire packet is via `run.sh`; see `results/reciprocal_run.txt` for new output. The literature audit compares selected primary-source sections and abstracts/excerpts, not every full article; independent specialist review remains necessary. No source repositories modified, no new experimental physics results or measured Ergodis performance.
