# Referee report — Literary assessment

**Manuscript:** *Forced Frobenius Ratios in Conjugate-Orthogonal Weil Representations*
**Author:** Tavis Rudd
**Revision:** `a7410686b181cbf5a26902fcacd3b7d35401ea75`
**Stage:** Independent cold reading
**Recommendation:** Accept subject to minor editorial revisions, conditional on mathematical review.
**Correctness:** Unadjudicated.

## 1. Cold inference and coverage

**Inferred reader.** A specialist in local representation theory or arithmetic geometry who works with Weil parameters, conjugate self-duality and residual conditions on Frobenius eigenvalues. A second natural reader seeks a supercuspidal representation with prescribed local properties for an arithmetic application.

**Question.** Given an even dimension and an unramified quadratic extension of local fields of odd residue characteristic, when can one choose an irreducible conjugate-orthogonal Weil representation and an arithmetic Frobenius lift so that the residual eigenvalues avoid an arbitrary finite set while their pairwise ratios avoid a prescribed finite set?

**Principal result.** Write \(n=p^a2^km\), with \((m,2p)=1\), and put
\[
t=\max\{0,k+1-v_2(q^2-1)\},\qquad
H_f=\operatorname{lcm}(2^tf,\operatorname{ord}_{m/f}(q^2)).
\]
Theorem 1.1 gives a necessary and sufficient condition on the forbidden ratio set \(C\). For some \(f\mid m\), it must miss \(R_\ell(H_f)\), the ratios between differently indexed roots of \(X^{H_f}-a\). The construction gives finite image and absolutely irreducible reduction.

**Decisive mechanism.** A cyclic permutation of lines permits movement of the roots of \(X^h-a\) while preserving their internal ratios. Conjugate duality supplies a square root of the Frobenius permutation on appropriately distinguished wild inertia blocks. An affine return calculation puts the required prime powers together on a single Frobenius cycle. Conversely, induction controls the cycle lengths, and a normal basis construction supplies enough independent variation to choose the cycle products in reciprocal pairs.

**Scope and memorable consequence.** Eigenvalue exclusions alone are always possible. Arbitrary simultaneous exclusions are possible precisely when \(2n_{p'}\mid q^2-1\). For a single forbidden ratio, two irreducible summands on a common lift suffice, and sometimes both are needed. The distinction between avoiding two ratios separately and avoiding them together is particularly memorable.

The essential qualifications are the universal quantifier on the eigenvalue exclusions, the freedom to choose the lift, the use of different indices even when residual eigenvalues coincide, and the wider class of representations admitted in the necessity argument. The finite set \(B_*\) is central to that last argument.

**Evidence and coverage.** I inspected all ten rendered PDF pages, the complete principal TeX file, all four included files (`obstruction.tex`, `construction.tex`, `choices.tex`, `application.tex`), the five bibliography entries, and the descriptive opening of the README. This included the title, abstract, complete theorem sequence, the substantive and routine proofs, the concluding examples and the back matter. I formed the initial reading from the manuscript before consulting the README. I used bounded local reads, made no changes and consulted no external sources, prior reviews or author dialogue.

## 2. Summary, contribution and significance

The paper turns an existence question about residual spectra into a finite arithmetic criterion. Its most interesting feature is the precision with which the obstruction and construction meet. An order computation for the Frobenius permutation would leave open the possibility that different cycles contribute different prime powers. The paper identifies the stronger fact required by the ratio problem and organizes the construction around the corresponding bound.

The subsequent results have an intelligible common origin. Section 4 extracts the single-ratio criterion, studies representations prepared before the exclusions are specified, and treats prescribed summands on one lift. Section 5 returns to the stated supercuspidal motivation, distinguishes the two sign questions and explains the extent of the construction obtainable by restriction from Peng's ordinary orthogonal case.

On the manuscript's account of the literature, the contribution goes appreciably beyond the motivating existence question. The criterion identifies exactly how that existence can fail under additional ratio restrictions. The common-lift result gives the failure a useful quantitative counterpart.

The significance appears substantial for a specialist readership. The method also has independent expository appeal because the obstruction can be understood well before the reader has mastered the inducing construction. Priority, novelty relative to the literature and the accuracy of the attributed results remain outside this assessment.

## 3. Audience, framing and correctness

The title is informative and well judged. “Forced” directs attention to the phenomenon that makes the problem interesting. The abstract gives sufficient arithmetic content to attract a reader who needs a usable criterion.

The manuscript assumes familiarity with Weil groups, inertia, induction, elementary local class field theory, normal bases and the language of local Langlands. These assumptions are reasonable for the inferred reader. The arithmetic Frobenius convention, the defining form and the treatment of repeated residual eigenvalues are supplied where needed. I would resist adding a general introduction to these subjects.

The editorial charter, venue and audience exemplars were withheld. **Charter comparison and calibrated audience assessment are N/A.** My judgments about readership and conventions are inferences from the paper.

**Correctness is unadjudicated.** I have provisionally accepted the stated mathematical claims. I found two matters of expression where a reader could momentarily attach a claim to the wrong object or quantifier. They are described below. I would also draw the managing editor's attention to the compressed use of the external correspondence and sign results in §5.2 for ordinary mathematical review. I have no independent finding of a defect there.

## 4. Exposition and organization

The paper has an unusually clear central progression. The opening elementary polynomial leads to the obstruction, the obstruction dictates the construction, and the construction explains the scope for changing the order of choices. The short proof of Theorem 1.1 on page 6 feels earned.

The hard proofs are generally well directed. Proposition 2.2 tells the reader exactly which return time is sought before introducing the valuation calculations. Lemma 3.2 proceeds through a more demanding succession of models, but the normal basis formula gives the reader something concrete to retain. Proposition 3.3 then brings the opening polynomial back into view.

The routine proofs are economical. Corollary 1.2 and Corollary 4.4 are particularly effective. The reader can see why the general theorem has yielded something simpler.

The greatest variation in readability occurs between the end of §4 and §5.2. The former has a succession of small, visible mathematical payoffs. The latter compresses several external identifications into a short space just before the final application.

### Dimension scores

I use 5 for competent writing with substantial friction, 7 for good specialist writing, 9 for exceptional writing and 10 for a rare benchmark.

| Dimension | Score | Evidence |
|---|---:|---|
| Structure | 9 | The obstruction and realization occupy complementary sections, with the applications following the completed argument. |
| Mathematical spine | 9 | The passage from \(X^h-a\) to one forced cycle and back to paired polynomials is sustained throughout. |
| Clarity | 8 | Strong local explanations of proof objectives. The early permutation summary and final correspondence discussion require rereading. |
| Elegance | 9 | The normal basis construction and the reciprocal variation of cycle products are exceptionally well exposed. |
| Precision of expression | 8 | Careful treatment of multiplicity, signs and hypotheses, with a few local ambiguities of reference and scope. |
| Surprise and delight | 9 | The dimension-ten example, the common-lift adjustment and the \(2+(n-2)\) consequence each supply a genuine discovery. |
| Rhythm | 8 | Good alternation of explanation and calculation. The concentration of subsidiary results in §4 and external machinery in §5 slightly changes the pace. |
| Economy | 9 | Little redundant navigation or defensive prose. Most qualifications do identifiable mathematical work. |

These scores concern the complete manuscript as writing. They carry no assessment of mathematical validity or comparative priority.

## 5. Passages worth protecting

**The opening question and its immediate answer, page 1.** “One cycle explains the difference” is an excellent sentence. The next two sentences justify its confidence. This is where I decided I wanted to continue reading.

**The close of §1, page 2.** The observation that the order of a permutation can combine prime powers from several cycles gives the reader a precise reason to want Proposition 2.2. It also explains the paper's relation to earlier structural results without an inflated novelty claim.

**The Chinese remainder argument, pages 3–4.** The sentence “One of \(0,1\) works because the two values differ by \(q^g-1\)” is a model of explanatory economy. A calculation that could have looked like a technical selection argument becomes almost visual.

**The normal basis formula, page 5.**
\[
\beta=\sum_{j\in J}j\alpha-\sum_{j\in J}js\alpha .
\]
The explanation by positive and negative supports makes the independence and the symmetry visible in the same object. Preserve its placement.

**The paired polynomials, page 6.**
\[
X^h-az,\qquad X^h-b/z.
\]
This is the paper's most satisfying display. It simultaneously recalls the first page, reveals what the construction has bought and makes the remaining finite avoidance argument plausible.

**The common-lift proof, page 8.** The warning about incompatible translations on nested tame radicals makes the change of uniformizer interesting. The instruction to choose the depth *after* restricting inertia is an equally good instance of emphasis serving the argument.

**The final examples, page 10.** The degree-eight collision in characteristic two gives real force to the multiplicity convention introduced on page 2. The ending is effective without a separate concluding section.

## 6. Prioritized editorial findings

### Major comments

I have no major revision request. The following two changes are the most important editorial improvements.

**1. Keep the order of quantifiers visible throughout the framing.**
*Location:* Abstract, page 1, Theorem 1.1 and the dimension-ten example on page 2, Theorem 4.3 on page 8.
*Severity:* Moderate, localized.

Theorem 1.1 clearly fixes \(C\) and asks for success for every finite \(B\). Its opening description in the abstract can initially be read as a criterion for avoiding \(C\) alone. The dimension-ten example mentions \(B=B_*\) midway through its account, leaving the scope of the final categorical sentence dependent on the reader carrying that qualification forward. The single-sentence equivalence in Theorem 4.3 likewise requires care over the scope of “for every finite \(B\).”

The reader cost is a temporary uncertainty about precisely what is impossible.

**Smallest remedy.** Put the universal eigenvalue-exclusion qualification into the first description of the criterion. Establish \(B=B_*\) before the incompatible exclusions in the example. In Theorem 4.3, make the universally quantified existence assertion one explicit side of the equivalence, following Theorem 1.1.

**Risk.** Repeating the full hypotheses everywhere would blunt the examples. A short contextual qualification is enough.

**2. Distinguish the two permutations in the first proof description.**
*Location:* Paragraph following Theorem 1.1, page 2, principal TeX lines 123–132.
*Severity:* Moderate, localized.

The sentences about a square root of the Frobenius permutation, the evenness of “its cycles” and “its affine action” place three distinct pieces of information under successive pronouns. At this point the reader has yet to learn the distinction between \(A\), \(A^2\) and the return \(A^g\) within an inertia space. That distinction is one of the most valuable ideas in the proof.

**Smallest remedy.** Introduce the letter \(A\) for the square root here, attach evenness explicitly to \(A\), and identify the affine action as its return to one inertia space. Use “products of the scalars” in place of “scalar products,” which briefly suggests a bilinear pairing.

**Risk.** Introducing the full notation of Lemma 2.1 here would turn a successful conceptual paragraph into a second lemma statement. One letter should suffice.

### Minor comments

**3. Make the dimension-ten example exact in its terminology.**
*Location:* Page 2, principal TeX lines 148–153.
*Severity:* Minor.

In characteristic seven, “the fifth roots” may be read as including the identity. The convention just established for \(R_7(5)\) makes the intended distinction relevant. Say “the nonidentity fifth roots” where the full forced set is meant. Retain the primitive fifth root in the initial comparison. The risk of this change is negligible.

**4. Give the divisor \(f\) a meaning slightly earlier.**
*Location:* Equation (3) and the paragraph after Theorem 1.1, page 2.
*Severity:* Minor.

The first encounter with \(H_f\) asks the reader to absorb a fairly elaborate expression before knowing what \(f\) measures. Consider moving the existing sentence identifying \(f\) with the prime-to-\(p\) part of the number of inertia constituents to the vicinity of (3). Phrase it prospectively to preserve the logical order. The risk is that premature proof terminology could interrupt the statement. I would make this move only if it remains a single sentence.

**5. Give the application one explicit point of orientation.**
*Location:* §5.2 and Corollary 5.1, pages 9–10.
*Severity:* Minor, of greater importance to readers approaching from arithmetic applications.

The paragraph on equivariance introduces deformation problems, level structures, matching orbital integrals and normalization in rapid succession. The reader reaches the precise distinction between the two signs only afterward. Moreover, “good” in Corollary 5.1 still depends on the cited definition.

Move forward the existing explanation that identifies the symmetric twisted form on the representation side and the sign involving the square of the outside lift on the Weil side. A short indication of which requirements of Peng's definition are being discharged would make the application easier to use independently.

The risk is an inaccurate abbreviated restatement of an external definition. Retain the citation and confine the gloss to the conditions actually being used. I would preserve the equivariance argument pending mathematical review.

**6. Minor typographical finishing.**
*Location:* Rendered pages 6 and 8.
*Severity:* Cosmetic.

The PDF is generally clean, with legible displays, effective section breaks and recognizable theorem hierarchy. The proof-ending square for Theorem 1.1 occupies a line of its own close to the foot of page 6. The last line of the proof of Corollary 4.4 is similarly short on page 8. These are reasonable candidates for final reflow if the proposed edits change pagination. No special typesetting intervention is warranted.

### Explanatory priorities

I would distinguish four kinds of explanatory work in making these revisions.

- **Essential to communicating the mathematical claims:** the quantifiers, different-index convention, distinction between the permutations, and the separate roles of \(S\) and \(F\).
- **Essential to the inferred specialist audience:** the reason a single cycle matters, the rôle of the wild degree and the distinction between sign conditions in the application.
- **Helpful to adjacent readers:** a brief gloss on the application of Peng's definition and an earlier interpretation of \(f\).
- **Dispensable anticipatory explanation:** a second general proof map, an inventory of every result of §4 in the introduction, or a tutorial on the local correspondence.

The manuscript already avoids most unnecessary metacommentary. In particular, the preliminary observation about unbounded entry sets in §4.2 earns its place by explaining the bounds in the next theorem. The restriction calculation in §5.1 likewise deserves to stay. It gives concrete content to the comparison with previous work.

## 7. Suggested opening architecture

Retain the present opening question, specifying that the ratio exclusions are fixed while the finite eigenvalue exclusions may be arbitrary. Introduce the cyclic polynomial immediately and let its invariance of ratios pose the problem of determining which cycles are unavoidable. Give the simultaneous divisibility consequence as the first indication of the answer. Then pass to the sign convention, the residual tests and the precise divisor criterion. Leave the dimension-ten example directly after the first corollary, where it can show why the full criterion is needed. This would preserve the author's direct entrance into the mathematics and require very little additional prose.

## 8. Editorial recommendation

**Accept subject to minor editorial revisions, conditional on a satisfactory mathematical report.**

The manuscript has a strong mathematical narrative, an intelligible hierarchy of results and several passages of exceptional explanatory economy. Its best writing makes the mechanism of the proof available to the reader in advance of the technical construction. The eventual return of the opening polynomial in reciprocal pairs is particularly fine.

I would make the limited clarifications concerning quantifiers and permutations before publication. I would welcome the remaining refinements at the author's discretion. No substantial reorganization, expansion of background, replacement of the conclusion or general stylistic revision is needed.

**Signed off — Independent literary referee**
Cold reading completed 14 December 2026
Mathematical correctness and external-source verification unadjudicated.
