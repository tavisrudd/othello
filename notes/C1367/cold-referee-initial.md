Referee report on *A Symmetric Cube Leading-Term Comparison for the Buhler–Schoen–Top Cycles*, by Tavis Rudd, December 2026.

PDF SHA-256: `143ce1d1c956250c8b718a6d4cc76fdfc31dd9a84af7538d15804a032c8b1377`.

I reviewed the six-page PDF alone. I did not consult its mathematical supplement, software, cited papers, or other project materials. In assessing the comparison theorem, I accept the computational inputs expressly stipulated in the manuscript; this report does not independently certify those inputs.

The manuscript compares the normalized quadratic Taylor coefficient of the symmetric-cube \(L\)-function of the elliptic curve 39a1 with the absolute height determinant of two projected Ceresa cycles arising from the Buhler–Schoen–Top construction. Its principal result is that a certified interval for
\[
q=\frac{L''(2)}{2\Omega R}
\]
contains exactly one positive rational of height at most \(10^8\), namely \(1/638976\). The manuscript also explains how absolute height normalizations are fixed independently of the derivative, reports a failed registered square-class prediction, and identifies a subsequent correction to the local exponent at 13. It explicitly leaves both exact rational equality and central vanishing open.

The work has a potentially useful contribution to computational arithmetic geometry. The significant part is the independent normalization of the cycle heights, including the rational frame corrections; rational isolation from a sufficiently narrow interval is elementary once those data are available. The comparison concerns a classical example for which independence and an approximate derivative were already known. Its additional value therefore lies in establishing the precise normalization and much sharper compatibility with an explicit rational, rather than in discovering an example of empirical order two.

The manuscript is commendably restrained about what its computation proves. A unique bounded-height rational in an interval is not a proof that the measured quantity is rational, and the paper does not claim otherwise. Similarly, the conditional statement about order two is correctly separated from a proof of central vanishing. The failed registered test is reported openly, with the correction identified as subsequent to the test.

On the stipulated numerical and analytic inputs, I find the proof of Theorem 1 sound. Two distinct reduced fractions with denominators at most \(10^8\) differ by at least \(10^{-16}\); the reported interval for \(q\) has width approximately \(1.01\times10^{-19}\). Once membership of \(1/638976\) is checked, uniqueness follows. The numerator restriction in the height definition causes no difficulty. The argument concerning vanishing order is also valid: if \(L(2)=0\), the even functional equation of the completed function gives vanishing first derivative, and positivity of \(L''(2)\), together with a regular nonzero completion factor, gives order exactly two.

The scale bookkeeping also appears internally coherent. Multiplying both cycles by six multiplies a two-by-two height determinant by \(6^4=36^2\). Dividing the full-difference cycles by two divides every height entry by four. The reciprocal diagonal’s factor \(4^3=64\) is explicitly separated from that operation. The square-class calculation and its correction are arithmetically consistent.

My principal reservation concerns how the paper presents the geometric calculation supporting these inputs. Section 3 contains most of the substantive new mathematics, but its current compression makes it difficult to distinguish established hypotheses, previously proved facts, new arguments, and validated numerical observations. I recommend major revision, directed at this issue rather than at repeating or enlarging the computational experiment.

Major comments:

1. **Make the status of the height calculation explicit.** Theorem 1 begins by stipulating “the geometric height inputs of Sections 2 and 3,” whereas the abstract and the surrounding presentation suggest a completed certified calculation of those heights. Section 3 mixes definitions, geometric assertions, analytical formulas, and numerical enclosures without identifying which statements the paper proves and which it assumes as externally certified inputs.

   A clean revision would state a geometric-height proposition giving the precise cycle convention, frame convention, transformation formulas, and numerical enclosure for \(R\). Its proof should distinguish the arguments supplied in the article from material delegated to the mathematical supplement. The comparison theorem could then cite that proposition alongside a separately stated derivative input. This would preserve the legitimate conditional comparison while making the scope of the claimed geometric contribution assessable.

2. **Give the reader a usable account of the rational function and its normalization.** The opening of Section 3 instructs the reader to form an addition divisor, add its inverse, and choose a rational function with the resulting divisor. The ambient construction, signed multiplicities, principality, and scalar ambiguity are not developed sufficiently for the subsequent normalizations to be readily understood.

   This matters because the scalar ambiguity is the central mathematical obstacle the paper claims to resolve. The manuscript should state explicitly how the family frame and the target-normalized function are related, and how their local scalar contributions produce the corrections in Table 1. A compact formula tracing that relationship would be more useful than additional narrative assurances of independence from the derivative.

3. **Expand the crucial geometric isolation steps.** Several statements in Section 3 bear considerable mathematical weight but are currently presented in a sentence or two: the degree-two restriction on the normal-function coefficient, the integral denominator bound of 1536, the determination of the residue, the finite-place cancellation, and the recovery of local orders from cusp constants.

   The mixed-cusp argument is especially compressed. It mentions a degree bound on \(|m|\) and a continued-fraction separation forcing \((n,m)=(0,-3072)\), but gives neither the numerical bound nor the enclosing inequality. The analogous diagonal discussion likewise refers to isolating lattice values without displaying the relevant intervals. The main paper should show at least the decisive bounds and inequalities. Lengthy chart computations may reasonably remain in a supplement, but the displayed argument should let a reader see why the isolation follows.

4. **Specify the numerical input contract more precisely.** The derivative enclosure is explicit, and treating it as a validated input is entirely acceptable for the stated comparison. The height side is less transparent: Table 1 gives truncated potentials, while the proof invokes “the unrounded input balls.” The manuscript does provide a very precise enclosure for \(R\), which could itself serve as the numerical input to the final division, but it should say so explicitly.

   There is no need to print dozens of redundant digits for every intermediate quantity. It would suffice to identify precisely the enclosures actually used for \(R\) and \(\Omega\), and state that the final interval follows from those and the displayed derivative enclosure. This is a request for a clear mathematical statement of the inputs, not for the article to reproduce the native software audit.

5. **Clarify the meaning of the additional numerical agreement.** Section 5 appropriately distinguishes the certified derivative from the separate 100-digit PARI calculation. Nevertheless, “absolute agreement within \(2.3\times10^{-44}\)” could describe either the discrepancy of numerical centers or an interval conclusion incorporating uncertainty in all remaining factors. The distinction matters because the derivative used for these extra digits is explicitly not the certified input.

   State whether these numbers measure a center discrepancy, a propagated height/period enclosure with a numerical derivative substituted, or another quantity. Label them accordingly. The published theorem should continue to rest only on its certified interval.

The exposition is strongest in Section 1 and in the short proof of Theorem 1. The quantity being compared, cycle-scaling sensitivity, rational height convention, and limits of the result are explained well. Section 4’s period discussion gives a useful concrete derivation rather than merely naming a normalization. Section 5 also provides a clear separation between the original prediction and the revised arithmetic interpretation.

The organizational weakness is the disparity between the accessible framing and the density of Section 3. That section is effectively the mathematical core of the article, yet is considerably less developed than the surrounding discussion. A modest expansion, organized around a few precise intermediate statements, would substantially improve the paper.

Minor comments:

1. Add explicit formulas immediately after Table 1:
   \[
   H_{AA}=(-P_A+c_A)/4,\quad
   H_{BB}=16(-P_{B'}+c_{B'}),\quad
   H_{AB}=(-P_{AB}+c_{AB})/4,
   \]
   where the \(c\)'s denote the corrections in the table. This would make the isogeny and half-difference factors easy to check.

2. Explain why the chosen reciprocal-isogeny sign changes the mixed entry but leaves the determinant unchanged. This would help distinguish a convention needed for the matrix from one affecting the final comparison.

3. In the proof of Theorem 1, “uniqueness on the registered list” could be replaced by “uniqueness among positive rationals of height at most \(10^8\).” The proof establishes the latter statement directly and does not require a literal enumerated list.

4. The title’s “leading-term” terminology is understandable, but the abstract or opening paragraph should immediately emphasize that the computed quantity is a quadratic Taylor coefficient and becomes a leading coefficient only under the stated central-vanishing condition. The manuscript already contains the ingredients for this clarification.

5. Give a stable bibliographic identifier or retrieval information for reference [3]. A dated version is useful but insufficiently locatable by itself.

6. The reference to `height-calculation.md` needs a formal supplementary-material citation and a clear indication that it accompanies the submission. A filename alone does not establish an archival mathematical reference.

My recommendation is **major revision**. I have not found a contradiction in the numerical comparison or its conditional vanishing-order conclusion. The paper also handles the failed prediction and the limits of numerical evidence responsibly. The reason for revision is that its principal mathematical contribution—the independent determination of the absolute height normalization—is not yet presented with sufficient structure and detail to assess from the article. A revised paper that clearly states its input contract and supplies the decisive geometric formulas and isolation bounds could make a useful focused contribution.
