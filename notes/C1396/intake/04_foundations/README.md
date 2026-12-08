# Consolidated reading edition — 2026-12-08

`main.tex` and `main.pdf` incorporate the known editorial/priority corrections and status updates. Mathematical proof bodies and verification programs are retained, not re-certified by this editorial pass. Original immutable sources and PDFs are in `90_archive/original_deliveries/` at the bundle root. The historical audit line numbers apply to the original ZIP sources, not this edition. See the root DISPOSITION and the editorial diff in `07_reproducibility/editorial_patches/`.

# Packet 1 — Conference networks

`main.pdf` is the research packet; `main.tex` and `preamble.tex` are its editable source. Build with `pdflatex main.tex` twice. Python scripts require Python 3, SymPy, NumPy and SciPy. Saved text files are the actual outputs of the corresponding scripts.

Run `python exact_orbits.py` for exact signed permutations, binary Hessian polynomials, algebraic orbit counts, deformation derivatives, the conference identity along the deformation and the normal Hessian polynomial. The scripts `explore.py`, `deform.py`, and `lift.py` are floating-point experiments, not completeness certificates. `sos.py` tests only one restricted degree-two Laurent Gram ansatz. No proof assistant or certified complete real-root isolation was run.

The mathematical arguments are research drafts and have not received external peer review. All bibliographic and priority boundaries should be checked before publication. The user’s source repositories are linked in the manuscript.
