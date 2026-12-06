# A Symmetric Cube Leading-Term Comparison for the Buhler–Schoen–Top Cycles

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24886219-blue.svg)](https://doi.org/10.5281/zenodo.24886219)

Tavis Rudd · December 2026

[Manuscript (PDF)](sym3-bst-comparison.pdf) · [TeX source](sym3-bst-comparison.tex) · [Mathematical supplement](height-calculation.md) · [Verification guide](verification/README.md)

**We prove that, for the elliptic curve $E=$ 39a1 and the two cycles on $E^3$ that Buhler, Schoen and Top construct at the parameter $t=5/2$, the ratio $L''(2)/(2\Omega R)$ agrees with $1/638976=1/(2^{14}\cdot3\cdot13)$ to about thirteen significant digits, and that no other rational of height at most $10^8$ lies in the certified interval.** Here $L''(2)$ is the central second derivative of the symmetric-cube $L$-function, $\Omega$ the primitive period and $R$ the height determinant of the cycles. The theorem is conditional on two stated inputs: geometric identities expressing the heights through transported complex potentials, derived in the accompanying supplement, and a computer-certified enclosure of $L''(2)$. Limits at degenerating fibres fix the finite-place height corrections independently of the $L$-value. The rational is consistent with the square-class condition that the local factors of the Bloch–Kato formula impose away from 2 and 3. Exact equality remains open.

## The comparison

For $E:y^2+xy=x^3+x^2+x$, let $L(s)=L(\mathrm{Sym}^3 E,s)$. In the half-difference normalization the absolute height determinant is $R=28850.69503841322385966\ldots$ and the primitive period is $\Omega=50.33566216074022234079\ldots$. The Buhler–Schoen–Top correspondence scales each of these two cycles by six, so its determinant is $36^2R$.

$$
\begin{aligned}
4.54545660104938243 &\le L''(2)\le 4.54545660104967553,\\
1.5650040064102056 &\le 10^6\frac{L''(2)}{2\Omega R}\le 1.5650040064103066 .
\end{aligned}
$$

Cusp limits fix the absolute height frames independently of the derivative. Among reduced positive fractions with numerator and denominator at most $10^8$, the interval contains exactly one. The certified relative agreement is within $3.3\times10^{-14}$. Dividing the separate numerical PARI derivative, to forty significant digits $4.545456601049529834269077181221457106880$, by the enclosure $0<\Omega-50.33566216074022234078618286433780697784<10^{-38}$ and the determinant bound $|R-28850.69503841322385966038480655407716724|<2.9\times10^{-34}$ gives an interval within $2.3\times10^{-44}$ of $1/638976$. PARI's value carries no certified error bound.

Under the leading-term formula, the matching rational divided by the local factor has even valuations away from 2 and 3. With the diagonal Tamagawa exponent $v_{13}(c_{13})=-1$ of Dummigan–Watkins, Proposition 4.2, the local factor is $12/(3^2\cdot13)$ and the quotient is $2^{-16}$, so the criterion holds. The arithmetic origin of this remaining power of two is open.

## Reproduction

From the paper root run `bash verification/replay.sh --check` for the portable arithmetic or `make release-check` for the computational checks, claim map and a byte-identical rebuild of the PDF. The geometric identifications and the validated derivative computation are inputs to the comparison. The supplement derives the height corrections, and the verification guide gives the transport, quadrature and native certificate replay commands. [Verification guide](verification/README.md) · [Claim map](verification/claim-map.json)

The direct and reciprocal diagonal balls and the mixed ball have separate transport records. The native certificate is paired with its local-data file and point-order check. [Diagonal transport](verification/stage2d/transport/transport.out) · [Mixed transport](verification/stage2d/transport/mixed.out) · [Derivative certificate](verification/stage2d/lvalue/sym3.cert) · [Native check](verification/stage2d/lvalue/ergodis-check.out)

## AI assistance

This project was developed with extensive assistance from OpenAI Codex and
Anthropic Claude. Under the author's direction, the systems assisted with
proof exploration, literature research, exact computation, verification,
and manuscript drafting and revision. The author checked the resulting
arguments, computations, code, and cited sources, reviewed and edited all
AI-assisted material, and assumes responsibility for all content.

## Citation

Tavis Rudd, *A Symmetric Cube Leading-Term Comparison for the Buhler–Schoen–Top Cycles*, December 2026, DOI
[10.5281/zenodo.24886219](https://doi.org/10.5281/zenodo.24886219). The repository
is `tavisrudd/sym3-bst-comparison` on GitHub.

## License

Creative Commons Attribution 4.0 International. [License text](LICENSE)
