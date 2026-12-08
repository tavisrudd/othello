# Research packet 05 — Period-one detector at 43

**Status:** partial solution. Actual Fano fixed-line sums remain unevaluated.

- `manuscript.pdf` / `manuscript.tex`: proofs, explicit four-term detector, conditional all-depth theorem, exact remaining calculation.
- `AUDIT.md`: trust boundary.
- `verify_tensor.py`: exact minor-based tensor calculation.
- `verify_local.py`: full 45x45 inverse pairing and independent exact Frobenius determinant checks.
- `verify_raw.py`: conjugacy expansion into raw logarithms.
- `verify_geometry.py`: nonsplit homogeneous Jacobian ideal smoothness check.
- `results/`: recorded logs and JSON certificates.

Reproduce with Python 3, NumPy and SymPy:

```sh
python verify_tensor.py
python verify_local.py
python verify_raw.py
python verify_geometry.py
```

Build manuscript with `pdflatex manuscript.tex` twice. SHA256SUMS covers distributed files before replay. No Sage runtime is required for these checks; actual geometric fixed-line enumeration is not implemented in this packet. The point-count predictions in the manuscript are not measured counts.
