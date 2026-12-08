# The expanding frontier of human-understandable mathematics

Research note and visual proof packet, 2026-12-08.

**Start with `note.pdf`.** The one-page `visual_abstract.pdf` is suitable for a first look or for sharing. The full seven-page note contains precise assumptions, proofs, and a falsifiable empirical protocol.

## Contents

- `note.pdf` — illustrated note: feedback loop, local explanatory barrier, branching phase transition, variable-environment bottleneck theorem, conditional complementarity, testing, limitations.
- `note.tex` — editable complete LaTeX source.
- `figures/*.tex` — vector TikZ figure sources, included by the main file. Two small diagrams are inline in `note.tex`.
- `visual_abstract.pdf` — first page of the note, separated as a standalone PDF.
- `visual_abstract.png` — raster preview of the same page.
- `RESPONSE_TO_STROGATZ.md` — optional first-person public response, not sent.
- `LITERATURE_AND_SOURCES.md` — exact searches, URLs, reading depths and priority disposition.
- `checks/verify.py`, `checks/results.txt` — exact rational-arithmetic finite checks of the illustrated recursion and decision examples.
- `SHA256SUMS` — file integrity manifest.

## Reproduction

Requires Python 3 (standard library only) and a LaTeX distribution with TikZ, amsmath, lmodern, hyperref, microtype and standard article packages. From the extracted directory:

```sh
python3 checks/verify.py
pdflatex -interaction=nonstopmode -halt-on-error note.tex
pdflatex -interaction=nonstopmode -halt-on-error note.tex
```

Optional PDF tools from Poppler:

```sh
pdfseparate -f 1 -l 1 note.pdf abstract-%d.pdf
mv abstract-1.pdf visual_abstract.pdf
pdftoppm -f 1 -l 1 -singlefile -r 160 -png note.pdf visual_abstract
```

Verify downloaded bytes (before rebuilding) with `sha256sum -c SHA256SUMS`.

## Scope

The main result is a mathematical compatibility statement, not an empirical prediction: absolute accessible-knowledge growth and an ever-widening relative capability gap can coexist. The main models use classical branching/percolation and decision theory. Their application to human-AI discovery is hypothetical. The packet does not prove that AI will be safe, that humans will always add value, that all mathematical results are explainable, or that the prior conference-network research is correct or novel.
