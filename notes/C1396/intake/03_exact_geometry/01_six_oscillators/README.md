# Consolidated reading edition — 2026-12-08

`main.tex` and `main.pdf` incorporate the known editorial/priority corrections and status updates. Mathematical proof bodies and verification programs are retained, not re-certified by this editorial pass. Original immutable sources and PDFs are in `90_archive/original_deliveries/` at the bundle root. The historical audit line numbers apply to the original ZIP sources, not this edition. See the root DISPOSITION and the editorial diff in `07_reproducibility/editorial_patches/`.

# Packet III — The dodecahedral Kuramoto landscape

8 December 2026. Working research manuscript, not peer reviewed.

- `main.pdf`: complete research manuscript; `main.tex`, `preamble.tex`, `dodecahedron.pdf`: editable source and figure.
- `verify_degree.py`, `degree.txt`: exact stationary identities, algebraic orbits, quartic irreducibility, Hessians, all 30 boundary Jacobians and quadratic obstructions, Hermitian block decomposition and persistent boundary count.
- `verify_orbits.py`, `orbits.txt`: exact signed/anti-signed group, binary census, Hessian checks and Hermitian first derivatives.
- `verify_graph.py`, `graph.txt`: direct integer tuple equality with the labeled generalized Petersen graph G(10,2).
- `explore_anisotropy.py`, `anisotropy.txt`: **numerical** Hessian experiment, not a proof of transverse stability.
- `make_graph.py`: optional vector graph drawing.

Run with Python 3 and SymPy; the ancillary exploration/drawing also uses NumPy, NetworkX, Matplotlib. The three exact scripts were executed successfully. The proof of completeness uses the projective proper-intersection argument in the manuscript, not the numerical experiment. Compile LaTeX twice with `pdflatex main.tex`.

No recently claimed AI-assisted mathematical breakthrough is assumed. The literature scan was selective, the Alpöge December 7 statements archive could not be retrieved directly, and neither the paper proofs nor the external claims have been independently refereed. The full Hermitian global comparison, complex-root splitting simplicity and anisotropy transverse stability remain open.
