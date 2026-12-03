# Codimension-two parity on Hilbert–Siegel families

The three-page note is in [PDF](hilbert-siegel-parity.pdf) and [LaTeX](hilbert-siegel-parity.tex).

From this directory, check the files and reproduce the lattice calculation with PARI/GP 2.17.3:

    sha256sum -c SHA256SUMS
    gp -fq saturation.gp </dev/null | diff -u saturation.txt -

The four input matrices are given at the end of the script. For each matrix the script checks irreducibility modulo two and saturation of its integral power basis. It computes the Smith factors of the two-symplectic-pair coefficient matrix and the rank of the diagonal restrictions modulo two. In degrees two, three and four, a separate computation using all coefficients of the exterior products gave the same ranks and Smith factors. Section 2 gives the integral left inverse in every degree.

Run pdflatex twice on hilbert-siegel-parity.tex to rebuild the PDF and its references.
