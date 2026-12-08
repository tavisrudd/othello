# A Symmetric Cube Leading-Term Comparison for the Buhler–Schoen–Top Cycles

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24886219-blue.svg)](https://doi.org/10.5281/zenodo.24886219) · Originally published 2026-12-06 ([10.5281/zenodo.24886220](https://doi.org/10.5281/zenodo.24886220))

Tavis Rudd · December 2026

[Manuscript (PDF)](sym3-bst-comparison.pdf) · [TeX source](sym3-bst-comparison.tex) · [Mathematical supplement](height-calculation.md) · [Verification guide](verification/README.md)

**We prove that, under stated hypotheses on the height computation and on a computer-assisted evaluation of the $L$-function, the following holds for the elliptic curve $E:y^2+xy=x^3+x^2+x$ (Cremona 39a4) and the two cycles on $E^3$ that Buhler, Schoen and Top construct at the parameter $t=5/2$: the ratio $L''(2)/(2\Omega R)$ agrees with $1/638976=1/(2^{14}\cdot3\cdot13)$ to about thirteen significant digits, and every other rational in the certified interval has denominator greater than $1.5\times10^{13}$.** Here $L''(2)$ is the central second derivative of the symmetric-cube $L$-function, $\Omega$ the primitive period and $R$ the height determinant of the cycles; central vanishing $L(2)=0$ is not proved. The hypotheses concern the frames, local orders and transported potentials of the height computation and the correctness of the $L$-value evaluation; the reduction of the heights to adelic means of rational functions, the local data of the $L$-function and the comparison itself are proved. Limits at degenerating fibres fix the finite-place height corrections independently of the $L$-value. An uncertified numerical value of $L''(2)$ agrees to thirty-eight digits. Exact equality remains open.

## The comparison

For $E:y^2+xy=x^3+x^2+x$ (Cremona 39a4, LMFDB 39.a4), let $L(s)=L(\mathrm{Sym}^3 E,s)$. In the half-difference normalization the absolute height determinant is $R=28850.69503841322385966\ldots$ and the primitive period is $\Omega=50.33566216074022234079\ldots$. The paper states the hypotheses (H1)–(H8) under which these enclosures hold: (H1)–(H6) for the height computation, (H7) for the continuation and functional equation, and (H8) for the validity of the native $L''(2)$ enclosure.

$$
\begin{aligned}
4.54545660104938243 &\le L''(2)\le 4.54545660104967553,\\
1.5650040064102056 &\le 10^6\frac{L''(2)}{2\Omega R}\le 1.5650040064103066 .
\end{aligned}
$$

Cusp limits fix the absolute height frames independently of the derivative. The interval contains $1/638976$, and any other fraction $n/d$ in it has $d\ge1/(638976\,w)>1.5\times10^{13}$, where $w<1.011\times10^{-19}$ is its width. Every point of the interval lies within relative distance $3.3\times10^{-14}$ of $1/638976$. Dividing the separate numerical PARI derivative, to forty significant digits $4.545456601049529834269077181221457106880$, by the enclosure $0<\Omega-50.33566216074022234078618286433780697784<10^{-38}$ and the determinant bound $|R-28850.69503841322385966038480655407716724|<2.9\times10^{-34}$ gives an interval within $2.3\times10^{-44}$ of $1/638976$. PARI's value carries no certified error bound.

Under a rank-two leading-term formula formulated in the paper by analogy with Dummigan–Watkins, Conjecture 2.3, and with the stated hypotheses on torsion, $13q$ should have even valuation at every prime $p\ge5$; the factor 13 is the Tamagawa exponent $v_{13}(c_{13})=-1$ of Dummigan–Watkins, Proposition 4.2, and the $\ell$-parts of $c_3$ and $c_{13}$ are trivial for $\ell\ge5$. For the matching rational $13q=1/(2^{14}\cdot3)$, so the test passes. It is a single parity bit at the prime 13: the powers of 2 and 3 are not determined.

## Reproduction

From the paper root, `make release-check` runs three checks. `bash verification/replay.sh --check` verifies the checksum manifest and recomputes in exact rational arithmetic, from the recorded enclosures, the cusp orders and integer separation, the periods, the height determinant, the interval for $q$, its denominator bound, the parity test and the PARI agreement; it also decodes the derivative certificate. It does not prove the geometric identifications, recompute the transport balls or rerun the native derivative computation. `verification/check-claims.py` checks that the numbers printed in the paper and this README follow from those enclosures and that the claim map matches the statements. The last step rebuilds the PDF and compares it byte for byte, which confirms the published file rather than the mathematics. The paper's appendices state the height inputs and the derivative certification; the verification guide gives the slower modes that regenerate the transport and cusp integrals and the native derivative replay. [Verification guide](verification/README.md) · [Claim map](verification/claim-map.json)

The direct and reciprocal diagonal balls and the mixed ball have separate transport records. The native certificate is paired with its local-data file and point-order check. [Diagonal transport](verification/data/transport/transport.out) · [Mixed transport](verification/data/transport/mixed.out) · [Derivative certificate](verification/data/lvalue/sym3.cert) · [Native check](verification/data/lvalue/ergodis-check.out)

## AI assistance

This project was developed with extensive assistance from OpenAI Codex and
Anthropic Claude. Under the author's direction, the systems assisted with
proof exploration, literature research, exact computation, verification,
and manuscript drafting and revision. The author checked the resulting
arguments, computations, code, and cited sources, reviewed and edited all
AI-assisted material, and assumes responsibility for all content.

## Citation

Tavis Rudd, *A Symmetric Cube Leading-Term Comparison for the Buhler–Schoen–Top Cycles*, December 2026, DOI
[10.5281/zenodo.24886219](https://doi.org/10.5281/zenodo.24886219). The repository · Originally published 2026-12-06 ([10.5281/zenodo.24888472](https://doi.org/10.5281/zenodo.24888472))
is `tavisrudd/sym3-bst-comparison` on GitHub.

## License

Creative Commons Attribution 4.0 International. [License text](LICENSE)
