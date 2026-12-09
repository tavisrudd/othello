# Symmetric seventh-power Griffiths classes — research packet

Prepared 8 December 2026 for Tavis Rudd. This is an exploratory research memorandum, not a claim that the global Sym^7 nonvanishing problem has been solved.

## Contents

- `sym7.pdf` — mathematical memorandum, including proofs, local computations, negative results, conditional theorem and next experiments.
- `sym7.tex` — complete editable LaTeX source.
- `verify.py` — standalone exact arithmetic certificate (Python 3.8+; standard library only).
- `results.json` — canonical recorded output of the verifier.
- `CLAIMS.md` — claim ledger, with the proof dependencies and limitations separated.
- `SHA256SUMS` — integrity hashes for the contents.

## Replay

```sh
python3 verify.py > replay.json
cmp results.json replay.json
sha256sum -c SHA256SUMS
```

To rebuild the PDF (a standard TeX Live installation with the packages specified in the preamble):

```sh
pdflatex -interaction=nonstopmode -halt-on-error sym7.tex
pdflatex -interaction=nonstopmode -halt-on-error sym7.tex
```

The verifier checks exact point counts, residue Frobenius determinants and eigenvalues, group operations, simple returning paths, twist classes, graph-matching combinatorics, modular eta quotient cusp data, and conditional field degree arithmetic. It is not a formal proof checker for the geometric and cohomological arguments. It does not verify the imported all-depth Kummer certificates or compute the graph intersection of a characteristic-zero seed.

## Research boundary

The finite-field calibration cycle realizes the 17-primary local target, but does not lift automatically to characteristic zero. The standard Prym parity-cycle route is ruled out by a weight obstruction. A genuine characteristic-zero cycle, followed by a compatible marked family, remains the key open task. All statements about global all-depth Sym^7 Griffiths classes and Selmer growth explicitly depend on that new input as well as the weight-independent prior arithmetic results. No priority or analytic rank claim is made.
