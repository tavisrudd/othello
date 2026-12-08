# Research packet 06 — Exceptional-set descent

The manuscript proves explicit squareclass and ramification constraints for H1, identifies lower-genus models for the sheet curve, separates the auxiliary prime from the coefficient prime in the Galois criterion, and proves a fixed-field rational-point reduction for the affine torsor. The autumn 2026 announcements are reviewed as untrusted conjectural inputs.

Reproduce with Python 3 and SymPy:

```sh
python verify_descent.py
python verify_parity.py
```

The JSON files include the complete residue tables, bounded rational searches, and descent results. The scripts use exact polynomial and integer arithmetic. The second script consumes the first script's output. Build the PDF with `pdflatex manuscript.tex` twice. See `AUDIT.md` for the precise trust boundary. No global height bound or complete rational-point enumeration is claimed.

## Consolidated revision (8 December 2026)

This active manuscript implements finding R4 of the red-team audit: the determinant-coset lemma now states the 6-smooth index hypothesis explicitly and distinguishes the arbitrary-coset criterion. The mathematical application and computational certificates are unchanged. The PDF has been rebuilt from the corrected TeX; the original audited archive and a source diff are preserved in the consolidated provenance folder.
