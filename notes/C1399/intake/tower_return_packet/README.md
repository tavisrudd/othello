# Packet 03 — Multiple return detectors and two-sided Kummer independence

Start with `manuscript.pdf` (proofs), then `AUDIT.md` (scope and imported assumptions). `manuscript.tex` is the editable LaTeX source. This is a research draft, not a refereed result.

## Results

- Existing detector primes 23 and 653 support forward depths divisible by 3 or 20, respectively, subject to the original detector and specialization inputs.
- The opposite orientation of the rational 3-isogeny supplies a second family; the path-field kernels are different at every depth. The exact normal-closure compositum degree is 2 * 3^(3n-1).
- Complete periodic ramification witnesses give full joint squareclass rank 2 * 3^n at every odd depth, and reverse-layer separation on an explicit additional set of even depths.
- At depth 20 both families are certified at coefficient 7 under the imported geometric hypotheses. They contribute 2 * 3^20 independent dimensions over a suitable finite extension.
- A period-one return at 43 identifies an open 17-adic detector problem. The 7-adic local target there is zero; no 17-adic cycle nonvanishing is claimed.

## Reproduce

From this directory, with Python 3.10 or newer:

```sh
sha256sum -c SHA256SUMS
python3 verify_returns.py
# Optional exact Jacobian smoothness checks (requires SymPy):
python3 verify_geometry.py
# Build PDF (standard TeX Live with amsmath, lmodern, hyperref, etc.):
pdflatex -interaction=nonstopmode -halt-on-error manuscript.tex
pdflatex -interaction=nonstopmode -halt-on-error manuscript.tex
```

The first program uses only the standard library and writes `results/certificate.json`. The optional second program writes `results/geometry.json`. The bundled `.log` files record successful executions. The certificate retains complete lifted multisets for each periodic state, not merely the terminal-hit indicators. The source equations and arithmetic tests are embedded in the programs; no network access is required for the checks.

## Source provenance

- https://github.com/tavisrudd/sym5-griffiths-tower — full Borel image, modular path convention, cycle transport, original 23-adic return argument.
- https://github.com/tavisrudd/sym5-fano-selmer — `sections/02-fano-cycles.tex`, `sections/03-independence.tex`, `sections/06a-fano-class-29.tex`.
- Research packets 01 and 02 from this project — Selmer descent, arithmetic separation, ordinary rational-endpoint lemma. The relevant endpoint and independence proofs are restated here.

Source URLs are live, not pinned to a commit; consult the exact detector rows quoted in the manuscript. No source detector replay or literature-priority claim is included. Earlier packets are not duplicated in this archive.
