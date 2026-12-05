Referee report on *Finite Height Contributions of Two Fano Cycles on the Fifth Power of an Elliptic Curve*, December 2026 draft

I reviewed the complete 73-page PDF, whose SHA-256 is `01eb4dd7d5b7475336259b8abee95ba094b0dff20d452e2d5be25c675ecb31fd`. My mathematical input was restricted to this PDF. I did not consult the cited papers, computational supplement, source code, earlier reviews, or other project materials, and I did not rerun computations. Accordingly, this report assesses the submitted arguments and their dependencies; it does not certify the external inputs or computational outputs.

My recommendation is **major revision before a decision on publication**. The manuscript contains substantial and potentially important mathematics. Its principal unconditional finite-height result is distinguished reasonably carefully from its conditional numerical regulator comparison. The remaining obstacle is not the numerical precision but the geometric and arithmetic identification of the functions whose potentials are continued. The exceptional-line argument makes this distinction particularly consequential.

1. Summary and contribution

The paper studies two explicit homologically trivial codimension-three cycles on the fifth power of the elliptic curve 176c2, projected to its symmetric-fifth motive.

Theorem 1.1 computes their finite height matrix in a specified rational-function normalization. All finite contributions vanish except the second diagonal contribution
\[
\frac{496}{45}\log 11.
\]
The calculation combines explicit marked degenerations of Fano surfaces, tropical squares on the Tate skeleton, lattice multiplicities, and an exact signed wall enumeration.

Section 5 replaces direct integration on a complex fivefold by continuation of normal functions in a one-dimensional parameter family. Under hypotheses G2 and G3, Proposition 5.13 gives a highly precise enclosure of the absolute height determinant. Proposition 6.1 independently encloses the analytic leading coefficient divided by the specified primitive period. Their conditional comparison places the ratio extremely close to
\[
q_0=\frac1{2^{13}11^3}.
\]

Section 7 develops the separate integral arithmetic: divisibilities of the cycle index, local factors, torsion factors, and primal/dual lattice comparisons. Proposition 7.3 formulates the leading-term prediction as an exact arithmetic criterion, rather than asserting that numerical agreement proves it. Section 8 gives a bounded recognition procedure and appropriately limits its probabilistic interpretation. Section 9 supplies two additional fibres with independent seven-adic Abel–Jacobi classes.

The paper also contains a substantial alternative source-Jacobian diagonal-height construction in Section 3. This is incomplete as a numerical check, but the distinction between its algebraic section, fitted complex section, and unevaluated elliptic correction is explicitly recorded.

2. Significance and scope

An explicit rank-two central height comparison for a symmetric-fifth motive would be a notable contribution. The finite-place calculation is interesting in its own right: positions and multiplicities of the tropical cells matter, and the paper supplies more than a numerical intersection table.

Several methodological features deserve positive mention:

- The local normalization is specified before numerical local heights are quoted.
- Scheme-theoretic degrees and coincident image multiplicities are retained.
- Existence of the geometric source is separated from numerical fitting of its differential equation.
- Exact compatibility is not inferred merely from a small monodromy residual.
- Rationality of the real ratio and equality with the recognized rational number remain explicitly open.
- The recognition search treats the exceptional primes without silently assuming square order there.

The scope is nevertheless unusually broad. The finite theorem, a source-theta construction, degeneration derivatives, integral filtered classes, exceptional-line intersection theory, certified complex continuation, analytic quadrature, and small-prime Selmer arithmetic each require substantial expertise. The central result would be easier to evaluate if the manuscript had a more sharply defined main narrative and more of the auxiliary material were placed in appendices or a separate paper.

The novelty statements on page 2 are qualified appropriately, but I cannot independently assess priority from a PDF-only review.

3. Correctness and principal mathematical comments

**A. The exceptional-line argument establishes a height correction only through several distinct comparisons.**

Comparison 2, Propositions 5.2–5.3, and Lemmas 5.4–5.8, pages 36–43, deserve especially careful treatment.

As printed, the intended chain is:

1. Proposition 5.2 identifies ordinary rigid Leray classes of the specialized projected cycles.
2. Lemma 5.4 supplies their unique Frobenius eigenlifts with compact support.
3. Proposition 5.3 and Lemma 5.5 compare the closure intersection with the parabolic cup.
4. The incidence normalization then gives
   \[
   m=32N c_+,\qquad N=3840.
   \]
5. The residue congruence and independent degree bound isolate
   \[
   m=17\,694\,720.
   \]
6. Lemma 5.8 and the additional frame condition convert this integer into the scalar relating the continued mixed frame to the normalized arithmetic frame.

The last step is essential. Lemma 5.8 explicitly gives
\[
32v_{11}(\lambda_{AB})
 =2m+v_{11}(H(7)),
\qquad
H=\operatorname{Nm}_a(F)/G^2.
\]
Consequently, the exceptional order alone does **not** establish
\(v_{11}(\lambda_{AB})=m/16\). That conclusion additionally requires the stated normalization \(H=\pm1\). To turn this valuation into the real scalar correction, one also needs the asserted support of \(\lambda_{AB}\) away from eleven.

Under those assumptions, the calculation is straightforward and important:
\[
v_{11}(\lambda_{AB})=1\,105\,920,\qquad
\frac{\log|\lambda_{AB}|}{7680}=144\log11.
\]
Thus G2 supplies a specific additive correction to the mixed archimedean height. This changes the off-diagonal entry and therefore the determinant. It is not merely a technical hypothesis allowing a pre-existing numerical answer to be interpreted geometrically.

The text recognizes the base-factor freedom on page 43, including multiplication by \(b(u)/b(-u)\). That is a strength. I recommend promoting the displayed norm identity and its consequences into the principal statement of Comparison 2 or Table 2. The reader should not have to reach page 43 to discover precisely which information the exceptional order does and does not determine.

**B. The geometric hypotheses need a more explicit existence and dependency statement.**

G2 and G3 are legitimate hypotheses for a conditional theorem. Their being unproved does not by itself invalidate Proposition 5.13. However, G2 includes assumptions about actual horizontal closures, all relevant boundary restrictions, incidence multiplicities, compatibility with the arithmetic probe, and the vertical orders of the normalized target section. G3 includes uniform assertions over whole collections of mixed-characteristic traits, especially at two and three.

These are substantial mathematical assertions. The manuscript should say more directly which parts are independently formulated geometric expectations, which are proved in the paper, and which essentially encode the still-unestablished frame identification.

In particular, the existence of a common model with the simultaneous properties required in Comparison 2(ii), and the validity of the arithmetic normalization in (iii), should be isolated as precise propositions or conjectures. A useful revision would state the conditional theorem first in terms of explicit, checkable model and divisor data, followed by a separate account of the evidence that the actual family satisfies them.

One should not demand an unconditional Beilinson–Bloch formula as a condition for publication. One should demand that the conditional theorem have clearly delimited hypotheses whose consistency and applicability are not obscured by the subsequent successful computation.

**C. The passage from ordinary classes to the incidence degree is the critical geometric junction.**

The weight arguments in Lemmas 5.4 and 5.6 are coherent as presented. Lemma 5.5 also gives a useful formal explanation of why fibrewise vanishing of one member of the pair suffices, even when the vanishing member varies with the fibre.

The difficult application lies in showing that the classes to which those lemmas apply are exactly the classes of the horizontal closures used in the incidence problem. Proposition 5.3 addresses this through refined restrictions, tropical measures, and component detection. This is much stronger than computing a tropical support or checking a primitive locally.

The paper should give a compact diagram identifying:

- the ordinary Leray classes;
- the actual closure classes on the common sixfold;
- their compactly supported lifts;
- the translated incidence classes;
- the arithmetic probe intersection.

Every arrow should be labelled either by a proved proposition or by the relevant clause of G2. This would substantially improve the referee’s ability to check that no boundary comparison is being supplied twice, or assumed in one formulation and presented as proved in another.

I did not find a direct contradiction in the printed formal argument. I also cannot certify that its model-theoretic and specialization hypotheses hold for the named family from this PDF.

**D. The finite theorem has a credible proof architecture, but the computational boundary must remain explicit.**

The fixed-radius degree lemma, pages 7–9, explains why determinant indices give actual local lengths, including inseparable residue lengths. The simultaneous smoothing calculation in Section 2.5 addresses an important issue: the endpoint equations remain coupled until the final coordinate change. The transition from the marked squares to the signed local mean in Proposition 2.7 keeps track of the trace, abscissa norm, valuation units, and projector denominator.

These are valuable details. Nevertheless, the full marked-offset calculations and the complete wall enumeration are not reconstructible from the PDF alone. The worked offset and crossing support the method but do not verify every input or output.

For publication, the supplement should receive a distinct computational review. That review should regenerate the marked inputs as well as reaggregate stored wall tables. The manuscript itself correctly notes that agreement of two counters on shared cells does not independently establish those cells.

**E. The source isolation is logically stronger than a numerical fit, but deserves specialist verification.**

Comparison 1 and pages 54–56 carefully distinguish a geometric filtered class, a forcing polynomial, and a choice of primitive. The integral denominator and the existence of a real Betti class precede numerical isolation. The discussion of equation (19) explicitly avoids treating a small residual as proof of exact compatibility.

This is good mathematical practice. The integral filtered cycle construction on pages 34–35, including its small-prime integrality and passage through the edge quotient, is nevertheless a major ingredient. It should be presented as a separately numbered proposition with its precise hypotheses. A reader should be able to cite the denominator theorem without citing several pages of an unnumbered comparison.

**F. The analytic enclosure is comparatively well delineated.**

Proposition 6.1 separates analytic continuation and functional-equation inputs from the additional use of central vanishing. The proof specifies coefficient bounds, quadrature parameters, tail estimates, period normalization, and outward interval division.

I found no evident elementary normalization inconsistency in this section. This remains an assessment of the written method, not verification of the numerical enclosures or the cited analytic inputs.

**G. The arithmetic criterion should remain separate from the real approximation.**

Proposition 7.3 makes the necessary realization, rank, nondegeneracy, index-finiteness, and Bloch–Kato finiteness assumptions explicit. The distinction on page 67 between a seven-adic unit on the arithmetic side and a valuation of an unidentified real ratio is particularly important and should be retained.

The small-prime arguments in Propositions 7.1–7.2 are substantial enough to require specialist checking. Their detailed claims about residual local conditions, integral ordinary filtrations, and exponential determinant factors cannot be certified by checking the final factorization alone.

Section 8 appropriately says that the recognition statistic measures coverage under a stated logarithmic model, not a probability that the conjecture is true. I would reduce the emphasis on the statistic: the high-precision agreement is mathematically interesting without assigning it a quasi-significance level.

4. Exposition and organization

Table 1 is helpful and should be retained. The main organizational weakness is the length and density of Section 5. Its unnumbered “Comparisons,” lengthy proofs, and scattered dependencies make it difficult to distinguish established conclusions from inputs to a conditional calculation.

I recommend:

- Number the degree-bound and denominator statements in Comparison 1.
- State the mixed-frame scalar theorem separately from the exceptional-order theorem.
- State the diagonal-frame theorem with a short list of exact residual hypotheses.
- Move detailed recurrence formulas and computational recipes to appendices while retaining the mathematical error estimates.
- Consider separating Section 3, which is not used in the reported determinant and remains numerically incomplete.
- Add a short dependency diagram for Theorem 1.1, Proposition 5.13, Proposition 6.1, and Proposition 7.3.

The title emphasizes finite heights, while much of the paper and the abstract emphasize a conditional global regulator comparison. Either the title or the structure should better reflect the intended principal contribution.

5. Minor comments

1. Distinguish consistently between a smooth total sixfold and a smooth morphism over the splitting curve. The Tate fibres make this distinction important in the wording of Comparison 2(ii).

2. Introduce the norm base factor \(H\) before stating the numerical mixed correction, and avoid using the same letter as the height matrix in nearby discussions.

3. The several uses of \(u\), \(s\), \(W\), and \(G\) are locally explained but remain burdensome. A notation table would help.

4. When reporting the determinant enclosure, state prominently that its many digits concern numerical propagation after the frame identifications, not the evidential strength of G2 and G3.

5. The common support assertions “on every trait” in G3 should remain visibly quantified. Checking selected endpoints or special residue models would not prove those assertions.

6. The references to supplementary files are often the only location of exact finite input specifications. For essential claims, add stable proposition or algorithm identifiers within the supplement, rather than relying solely on filenames.

7. The experimental calculations in Sections 3 and 9 are appropriately qualified. Their uncertainties should remain adjacent to the numerical observations.

6. Editorial recommendation

I recommend major revision, followed by both a geometric referee assessment of Section 5 and a computational audit of the essential certificates.

The manuscript’s strongest publication case is the explicit finite-height theorem together with a precisely delimited conditional global comparison. I would not recommend acceptance on the strength of the forty-plus-digit agreement alone. The exceptional-line computation shows why: identifying its cup product and exceptional order is only part of identifying the actual height; the norm base factor and arithmetic support are indispensable.

The draft is notably candid about several limitations and contains substantial arguments aimed at closing genuine normalization and specialization gaps. A revision that makes the remaining hypotheses more precise, separates their consequences from their verification, and simplifies the main dependency structure could make a valuable contribution.
