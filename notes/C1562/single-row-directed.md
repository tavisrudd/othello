**Verdict.** The rational single-character row survives the check under (D). I find no missing denominator or rank contribution in the even calculation. There is one incorrect unit justification on the diagonal, readily repaired using the paper’s existing hypotheses, and two source misprints worth distinguishing from errors in the manuscript. All PDF references below are to LTXZZ, arXiv:1912.11942v3.

### 1. Maps and scalars

Construction 5.8.3 (pp. 79–80) gives precisely the displayed \(j\) and the two tests after cup product. For \(N=6\), the dagger generator uses \(\xi\), the circle generator uses \(\xi^2\), and the bullet generator is the fundamental cycle pushforward. The bundle on p. 111 combines the divisor and Lie matrices of Propositions 5.8.8–9 (pp. 82–83) with coefficients \(2,u\). Writing \(C=T^{\circ\bullet}\), \(B=T^{\bullet\circ}\), the resulting matrix after precomposing and postcomposing the bullet coordinate is
\[
M=\begin{pmatrix}
u^3&-uI\\
-uI&I(2R+uT)
\end{pmatrix}.
\]
The required intertwining holds termwise by the last display on p. 157.

The manuscript correctly repairs the printed \(p+3\) on pp. 82–83 and \(q+3\) on p. 157. Theorem 5.7.8 (p. 78) gives \(p^3+1\), independently confirmed by Lemmas B.2.4 and B.3.2 (pp. 152, 155). The excess bundle on p. 78 gives exactly the stated alternating sum.

A second source misprint occurs in (5.20), p. 83. Its \(c_{r-1}\) must be \(c_{r-j-1}\). The component has dimension \(r-j\) by Lemma 5.7.4 (p. 74), and Proposition A.2.4(2) (p. 146) applies with this smaller rank parameter. This recovers the quoted Lie coefficient.

Notation 1.3.1 (p. 9) and Lemma B.3.4 (p. 156) confirm the derivative formula and its minus sign. Directly from the paper’s squared residual spectrum, the normalized pairs are
\[
(13,9),(6,5),(4,22)\pmod {29}.
\]
Consequently \(x_i=0,18,4\), respectively, and
\[
I=6,\quad R+uT=10,\quad D=24,\quad
\det M=7,\quad uD=17\pmod {29}.
\]
Thus the denominator is genuinely a unit.

### 2. Rank and character restriction

The restriction injection is valid. In the three-column complex on p. 85, \(E_2^{0,4}=0\) follows from concentration. A boundary supported solely on the bullet has zero circle Gysin, which is injective since the intersection is a degree-\(u\) hypersurface (pp. 61, 143).

For the primitive contribution, (5.13), p. 72, counts the \(\Omega_6\)-multiplicity. Proposition C.2.1(2), p. 164, gives one Borel-fixed dimension, hence multiplicity at most one in an unramified principal series by compact restriction and Frobenius reciprocity. Lemma C.2.2(1), p. 165, supplies a hyperspecial vector under the stated exact exclusions. Counting the same global multiplicities and away invariants therefore gives the claimed upper bound.

**Make the local compatibility step explicit** at lines 134–166. Equality away from \(\Sigma(p)\) makes the relevant \(\Pi_0\) an automorphic base change in Definition 3.2.3 (pp. 26–27). Invoke Proposition C.3.1(2), p. 170, or its assumed generic-packet counterpart under (D), to identify base change at the omitted place. Strong multiplicity one alone does not supply this local identification. This is a conditional classification input already contemplated by (D).

### 3. Row and products

Multiplying Lemma 5.9.3(7), p. 86, by \((I,0,uC)\) gives
\[
(0,0,\;C(uR^\bullet-BC)).
\]
Precomposing the last column by \(B\) gives \(IG\). Both incidence signs reverse together relative to p. 85, preserving the composite. Direct multiplication gives
\[
(I,u^2)M=(0,uID),
\]
proving the manuscript’s formula. Rational semisimplicity follows from the definite-function realization and restriction injection. No integral character projector is required.

Construction 5.11.7 (pp. 104–105) indeed factors into the indicated tests. On edge \(12\) the \((4,6)\) contribution is the even row. The \((6,4)\) contributions and both odd-circle sources vanish by Lemma 5.9.2(3), p. 85. Edge \(02\) integrates pullbacks to zero. The exceptional table also checks, including the two positive transverse terms and negative self-intersection at vertex \(2\) (pp. 98, 105, 125).

**Necessary repair at lines 238–239.** Proposition B.4.3(2), p. 159, gives \(p^{12}\prod_i(\alpha_i+\alpha_i^{-1}-2)\). The required exclusion is an additional \(+1\) pair. The simple central \(+1\) already established in `06c-integral-reciprocity.tex` supplies it. The negative-pair exclusion concerns \(I^\circ\) in part (1). The diagonal scalar itself agrees with pp. 102, 126.

### 4. Further weakening

For this lemma alone, rational degree-four concentration at the target character suffices. Exact exclusion of the two exceptional pairs suffices in place of temperedness. The row needs \(I\ne0\) and \(uD\) a unit, with \(I\) a unit needed separately for the diagonal.

Even odd-stratum freeness can be dispensed with here. Over the coefficient DVR, integral Künneth splits noncanonically as modules, so external products span modulo torsion. The scalar test kills torsion. This removes the odd primitive-vanishing and dual-localization arguments from this particular product check, without asserting their dispensability elsewhere.
