# Sharp leakage costs for local logical gates

An eight-page technical manuscript with proofs, an internal red-team record and reproducible verification.

The central claims are a distance-dependent control-action integral bound, matching constructions at growing distance, and the sharp static mean-leakage law A_d(L) = (π + o(1)) d/L in the joint regime d → ∞ and L/d → ∞. The paper defines the optimizations and their scope precisely.

## Contents

| File | Purpose |
|---|---|
| manuscript.pdf | Revised manuscript |
| manuscript.tex | Complete LaTeX source |
| REVIEW.md | Findings, corrections, scope and remaining questions |
| verify.py | Exact construction checks and LP comparisons |
| verify_transport.py | Physical-code and block-matrix tests |
| verification-results.txt | Construction and LP output |
| transport-results.txt | Transport-test output |
| requirements.txt | Tested Python dependency versions |
| Makefile | Build and verification targets |
| SHA256SUMS | Checksums of the package files |

## Reproduction

The tests were run with Python 3.12.16, NumPy 2.3.5 and SciPy 1.17.0. From this directory, use `make verify` in an environment containing the dependencies in `requirements.txt`. The commands write the two result files and fail if a required check fails. `OPENBLAS_NUM_THREADS=1` is set by the target for predictable resource use.

`make paper` builds the manuscript with a working pdfLaTeX installation and the geometry, amsmath, amsthm, amssymb and hyperref packages. Two passes resolve the references. Generated PDF bytes can vary across TeX versions.

## Review status

Separate AI reviews found no substantive mathematical flaw and led to more precise prior-work attribution. This is an internally reviewed research manuscript. No external peer review or formal proof certificate is claimed, and priority remains subject to further literature review. Authorship is unassigned.

The original code subspace is fixed. Active recovery and moving-code protocols are outside the statements. The sharp constant applies to static mean leakage. The optimal peak constant, the time-dependent constant and a classification of transversal rigidity remain unresolved.
