# Reproducing the manuscript and visual companion

From the repository root with Nix flakes enabled, run `make check`.
The locked environment supplies Python, pdfLaTeX and Poppler.
The two targets can also be run separately.

- `make manuscript` runs three passes in a temporary directory and
  compares the resulting PDF byte for byte with main.pdf.
- `make visual` runs two passes on visual_proof/distribution_visual_proof.tex,
  then renders the cover and eight plates at 180 dpi. It compares the PDF
  and all nine PNG files with the copies used in the README.

Both builds check the final log for warnings, overfull boxes and missing
characters. After editing the sources, `make update` replaces the two
PDFs and the page images. Run `make check` again before committing.

The build verifies the typesetting. The derivations, including the
polynomial identities and the choice of the real branch in Section 4,
are given in the manuscript.
