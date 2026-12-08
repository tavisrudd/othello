# Consolidated reading edition — 2026-12-08

`main.tex` and `main.pdf` incorporate the known editorial/priority corrections and status updates. Mathematical proof bodies and verification programs are retained, not re-certified by this editorial pass. Original immutable sources and PDFs are in `90_archive/original_deliveries/` at the bundle root. The historical audit line numbers apply to the original ZIP sources, not this edition. See the root DISPOSITION and the editorial diff in `07_reproducibility/editorial_patches/`.

# Packet 2 — Synchronization frontiers and structural rigidity

`main.pdf` is the research packet; `main.tex` and `preamble.tex` are its editable LaTeX source. Build with `pdflatex main.tex` twice. Run `python experiments.py` (Python 3 and NumPy) to replay the exact integer and rational balanced-cut calculations, numerical winding-cell and phase-kick checks, and fixed-seed complete-graph hitting-time experiments. `experiments.txt` is saved output.

The analytical proofs are working research derivations, not Lean certificates or externally refereed results. The reported December 2026 critical-connectivity bounds and cubic-graph result have not been independently audited. References and priority boundaries are in the manuscript.
