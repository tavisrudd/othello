# Reproducing the manuscript

From the repository root with Nix flakes enabled, run `make check`.
The locked environment supplies Python and pdfLaTeX. The build runs
three passes in a temporary directory, checks the final log for warnings,
overfull boxes and missing characters, then compares the resulting PDF
byte for byte with main.pdf.

After editing the source, `make update` replaces main.pdf with the new
build. Run `make check` again before committing.

The build verifies the typesetting. The derivations, including the
polynomial identities and the choice of the real branch in Section 4,
are given in the manuscript.
